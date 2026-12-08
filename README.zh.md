# skill-chains：技能链在哪里断？

CSCI 2951X 期末项目。这份文档给组里每个人看，按顺序讲研究问题、基本概念、世界和技能、怎么运行、每个文件的用途、每个结果文件和图怎么读，最后是目前的结论和进度。英文版见 [README.md](README.md)。

我们做了一个简化版的 Crafter 小世界，让写好的技能按固定顺序一个接一个地完成任务（比如做一把铁镐），然后研究链条在哪一步断、为什么断、agent 自己能不能看出来，以及断了怎么修。

---

## 1. 研究什么

### 1.1 例子

任务是做一把石镐，技能顺序如下：

```
get_wood → place_workbench → make_wood_pickaxe → mine_stone → walk_to_workbench → make_stone_pickaxe
```

单独测试时每个技能都没有问题。`mine_stone` 的子目标是背包里有足够的石头，它会自己走到矿区去挖，挖够就停。`make_stone_pickaxe` 只要有 1 木头、1 石头，工作台又在身边（周围 3×3 范围内），每次都能做成。

如果链条里少了 `walk_to_workbench`，链就会断。`mine_stone` 正常结束时人在矿区，工作台却在基地，`make_stone_pickaxe` 没法开始。两个技能本身都没错，问题出在交接上，这正是我们要研究的。实验里的 declared 链（3.4 节）就是这样断的。

### 1.2 研究问题、假设和实验

研究问题和 proposal 一致：固定顺序的技能链失败时，失败发生在哪一类交接（L1–L4）？只看两两交接能不能预测整条链？agent 在运行时能不能认出是哪一类？每一类该怎么修？

两个假设：

- H1：大多数失败是 L4（交接不匹配），并且两两交接的成功率可以预测整条链。
- H2：换成真实规则后，L1 和 L3 会消失，L4 仍然存在。

| 实验 | 内容 | 代码 |
|---|---|---|
| Stage 0 | 学到的 I'、T' 单独看准不准；技能从合法状态出发能不能完成 | `experiments/stage0.py` |
| 实验 1 | 衔接矩阵：A 做完以后 B 成功的概率 | `experiments/matrix.py` |
| 实验 2 | 把矩阵格子沿链条相乘，和实际跑出来的成功率比较 | `experiments/predict.py` |
| 实验 3 | 整条链失败时各类断点的占比，检验 H1、H2 | `experiments/failures.py` |
| 实验 4 | 每次只改一个因素（数据量、乐观/悲观、随机性），看失败怎么变化 | `experiments/knobs.py` |
| Handbook 第 1 部分 | agent 只看自己能观察到的东西，能不能认出断点类型 | `experiments/runtime.py` |
| Handbook 第 2 部分 | 每类断点的修法和修完的效果 | `experiments/fixes.py` |
| L2 的形式化 | 老师批注里要求的，执行中途失败的概率公式 | `experiments/l2_model.py` |
| L4 占多数的条件 | 只用已有数据，单独报告 | `experiments/l4_conditions.py` |

### 1.3 不研究什么

- 不研究怎么选技能。链条顺序是事先定好的，执行时控制器不做决定。
- 不用 LLM。规划器（`skills/planner.py`）只在实验之前离线生成链条，执行时不参与。
- 不学技能本身。技能的动作是写好的脚本，我们只学什么时候能开始（I'）和什么时候算完成（T'）。

---

## 2. 基本概念

### 2.1 技能是 option

每个技能是一个 option，由三部分组成：

| 部分 | 含义 | 例子：`make_stone_pickaxe` |
|---|---|---|
| I，开始条件 | 哪些状态下可以开始 | 有 1 木头和 1 石头，工作台在身边 |
| π，动作 | 每一步做什么 | 原地合成 |
| T，结束条件（子目标） | 什么时候算完成 | 背包里有石镐 |

真实规则是代码里写好的 I 和 T。学到的规则 I'、T' 是决策树（`learning/models.py` 里的 `TreeModel`），只能看状态的特征 f(s)，也就是背包、耐久、所在区域，以及工作台和熔炉在不在身边。

每个技能用 n 次真实运行训练，n 取 5、20、50、200。训练用的起点是这样得到的：agent 按一条会用到这个技能的链玩到这一步，再随机多走几个技能（`learning/data.py` 里的 "play"）。I' 估计的成功概率不低于 0.5 就开始，T' 的估计不低于 0.5 就算完成。结果表里的 true 指直接用真实的 I 和 T，相当于学得完全正确。

### 2.2 四类断点

每次失败只记一个标签，就是沿链条最先出现的那个。

```
上一个技能结束 ─L4/L1─▶ A 开始 ─L2─▶ A 执行 ─L3─▶ A 结束 ─L4/L1─▶ B 开始 ...
```

| 标签 | 含义 | 本项目里的例子 |
|---|---|---|
| L1 | 状态其实可以开始，学到的 I' 却说不行（I' 太悲观） | n=5 的树没见过成功的例子，学成了永远不能开始 |
| L2 | 在真实 I 里开始，执行到一半失败 | 挖石头时镐子耐久用完 |
| L3_early | T' 说完成了，子目标其实没达到 | 只挖了 1 块铁就停，后面做铁镐时缺铁 |
| L3_late | 子目标已经达到，T' 不让停 | 我们的世界里没出现过 |
| L4 | 上一个技能正常结束，但留下的状态不在下一个技能的真实 I 里 | 挖完石头人在矿区，做石镐需要工作台在身边 |

L4 还分三种情况。L4_detected 是 I' 也判断不能开始，agent 知道自己卡住了。L4_undetected 是 I' 误判为可以开始，技能开始后失败。proposal 里说的“乐观的 L1”就是 L4_undetected，所以结果表里另有一列 L1_proposal = L1 + L4_undetected。L4_worn_out 是镐子耐久不够，下一个挖矿技能开始不了。

L2 也有一个 L2_detected：状态在真实 I 里，但这一次注定会失败，I' 没让它开始。技能没有执行，所以它不算执行中的失败，结果表和图里和 L2 分开统计（紫色）。这个“注定会失败”是在复制的世界里用同样的随机数试跑一次得到的，所以在世界 B 里，同样一次拒绝算 L1 还是 L2_detected，取决于一次随机结果。

打标签的代码是 `diagnostics/label.py` 里的 `label()`，用的是模拟器掌握的真实信息（真实的 I、T 和执行结果）。

### 2.3 L2 的公式

这是老师批注里要求的形式化。世界里执行时唯一的随机来源是采集失败：每次采集以概率 p 失败。另外，每次挖矿不管成不成功都消耗 1 点镐子耐久。新镐子耐久为 D，做任何一把镐都会把耐久恢复到 D。一个还需要 k 个矿的挖矿技能，如果从耐久 d 开始（d ≥ k，也就是在 I 里），失败的概率是

    P(L2 | d, k) = P(Binomial(d, 1 − p) < k)

成功时用掉的次数服从截断在 d 的负二项分布，剩下的耐久就是下一个挖矿技能的起点。剩下的耐久小于下一个技能的 k，就是 L4_worn_out。因此 L2 和磨损造成的 L4 原因相同，都是镐子用完了，区别只是用完的时间：在技能执行中用完算 L2，在两个技能之间用完算 L4。把耐久沿链条当成马尔可夫链来推，可以精确算出每一步的 P(L2)、P(L4) 和整条链的成功率。代码和验证在 `experiments/l2_model.py`。

### 2.4 运行时的症状

agent 看不到真实的 I、T 和标签。它能看到每个技能开始和结束时的 f(s)、I' 有没有让技能开始、T' 有没有触发、某个动作有没有生效，以及自己的目标。`diagnostics/label.py` 里的 `label_runtime()` 只用这些信息得出症状：

| 症状 | agent 看到的情况 | 按规则可能对应的标签 | 实测结果 |
|---|---|---|---|
| `ok` | 每个 T' 都触发了，目标物品在背包里 | ok、L3_early、L4 | 全部是 ok |
| `refused_first` | 第一个技能就被 I' 拒绝 | L1、L2 | 没出现过 |
| `refused_pickaxe_broken` | 挖矿技能被拒绝，耐久为 0 | L4、L1、L2、L3 | 全部是 L4（磨损） |
| `refused` | 其他技能被 I' 拒绝 | L1、L2、L3、L4 | L1、L2_detected、L4_detected 混在一起 |
| `stalled_pickaxe_broken` | 挖矿技能的 T' 一直没触发，结束时耐久为 0 | L2、L3、L4、other | 大多是 L2：真实规则 100%，n=200 99.6%，n=5 81%，其余是 L4_undetected |
| `stalled` | 技能的 T' 一直没触发，步数用完 | L2、L3、L4、other | 世界 A n=5 时 97% 是 L3_early，也就是更早的某个技能停早了 |
| `goal_missing` | 所有 T' 都触发了，目标却不在背包里 | L3_early、L4 | 没出现过 |

---

## 3. 世界、技能和链

### 3.1 世界

代码在 `env/world.py`，是 Crafter 科技树（Hafner 2021）的简化版。地图从西到东分成森林、基地、矿区三个区域。

- 物品有木头、石头、煤、铁，木/石/铁三种镐和三种剑。工作台和熔炉是放在地上的站点，不在背包里。
- 配方数量和 Crafter 一样：工作台要 2 木头，熔炉要 4 石头，木镐或木剑要 1 木头，石镐或石剑要 1 木头和 1 石头，铁镐或铁剑要 1 木头、1 煤、1 铁，而且工作台和熔炉都要在身边。
- 砍树不需要工具，挖石头和煤要木镐或更好的镐，挖铁要石镐或更好的镐。每个格子只能采一次，挖矿会消耗镐子耐久。
- 只能在空地上走，树、石头、矿和站点都会挡路。
- 主实验用 20×20 的地图，额外实验用 40×40，10×10 只给单元测试用。每张地图都保证能做完整棵科技树，资源够用而且走得到。
- 和 Crafter 的区别写在 `env/world.py` 开头，比如没有朝向、没有怪物和钻石、所有镐子共用一个耐久。
- 完整的规格见 [docs/spec.md](docs/spec.md)，包括地图生成、配方、动作、16 个特征、每个技能的 I 和 T、所有链，以及每类断点实际从哪里来。

### 3.2 世界条件

| 名称 | 设置 | 用途 | 结果文件名里的标记 |
|---|---|---|---|
| 验证条件 | 固定地图，没有随机性 | 真实规则下每条主链都应该成功，否则说明有 bug | 无 |
| 世界 A | 每局重新生成地图，没有采集失败和磨损 | 主结果，失败只来自位置变化和学习误差 | `generated` |
| 世界 B | 世界 A 加上采集失败率 0.2、镐子耐久 10 | 主结果，另外加上执行中的随机性 | `generated+fail0.2` |
| 40×40 | 世界 A、B 换成 40×40 地图 | 额外实验，看地图变大后结论是否不变 | `...+map40x40` |
| 实验 4 的基准 | 和世界 B 相同 | 每次只改一个因素 | 无 |

### 3.3 技能

`skills/library.py` 里一共 17 个技能：

| 类型 | 技能 |
|---|---|
| 行走 | `walk_to_forest`、`walk_to_base`、`walk_to_mine`、`walk_to_workbench`、`walk_to_furnace` |
| 采集 | `get_wood`、`mine_stone`、`mine_coal`、`mine_iron`。自己走到最近的资源，采到整棵科技树需要的数量 |
| 放置 | `place_workbench`、`place_furnace` |
| 合成 | `make_wood_pickaxe`、`make_stone_pickaxe`、`make_iron_pickaxe`、`make_wood_sword`、`make_stone_sword`、`make_iron_sword`。原地合成，不走动 |

每个技能只保证自己的子目标，不知道前后接的是哪个技能。我们约定不为了制造或避免某类断点去改技能。

### 3.4 链

| 链 | 数量 | 来源 | 用在哪里 |
|---|---|---|---|
| 主链（`MAIN_CHAINS`） | 18 | 14 条 `moves/...` 由规划器生成，规划器知道采集技能会让人走动，铁镐和铁剑各 4 条，其他目标各 1 条；另外 4 条 `v1/...` 是旧世界里手写的链 | 所有主结果 |
| `v1/iron_pickaxe` | 1 | 手写 | 没通过验证条件，没有随机性时也断在 L4，单独报告 |
| declared 链 | 36 | 规划器的另一个模型生成，它以为采集之后人还在原地，这个假设不对 | 只用在修法实验和 L4 条件报告里 |

### 3.5 种子和运行次数

主结果（Stage 0、实验 1–3、Handbook 第 1 部分）用 30 个种子，每条链每个种子跑 200 次。实验 4 和修法实验按 proposal 用 10 个种子，每条链跑 50 次。表格里都是种子之间的均值 ± 标准差。n=5 的标准差很大，这不是噪声：有些种子的树学错了一条规则，有些没有。

---

## 4. 怎么运行

```bash
pip install -r requirements.txt
```

```bash
python -m pytest -q
```

下面是完整复现的命令。世界 B 要加 `--collect-fail 0.2`，40×40 再加 `--map 40x40`，`--workers` 设成 CPU 核数。

```bash
python -m experiments.stage0   --layout generated --workers 10
```

```bash
python -m experiments.matrix   --layout generated --workers 10
```

```bash
python -m experiments.predict  --layout generated --workers 10
```

```bash
python -m experiments.failures --layout generated
```

```bash
python -m experiments.runtime  --layout generated --workers 10
```

```bash
python -m experiments.knobs --base-fail 0.2 --workers 10
```

```bash
python -m experiments.l2_model
```

```bash
python -m experiments.fixes --workers 10
```

```bash
python -m experiments.l4_conditions
```

脚本之间有先后顺序：`matrix` 在 `predict` 之前，`predict` 在 `failures` 之前；`l2_model` 要等 `predict` 和 `knobs` 跑完；`l4_conditions` 要等 `fixes` 和 `knobs` 跑完。原始数据存在 `results/**/*.json`，文件太大没放进 git，用同样的命令可以原样重建。如果只想根据已有的 json 重新生成报告，`stage0`、`matrix`、`predict`、`runtime`、`fixes`、`knobs` 加 `--resummarize` 就行；`failures`、`l2_model`、`l4_conditions` 本来就只读已存的数据，直接再跑一遍即可。

---

## 5. 每个文件的用途

### 代码

| 文件 | 用途 |
|---|---|
| `env/world.py` | 世界：地图生成、状态、三个基本动作（走、采集、合成或放置）、随机性参数、特征 f(s) |
| `env/cli.py` | 所有脚本共用的世界参数（`--map`、`--layout`、`--collect-fail`、`--durability`），同样的参数生成同样的世界 |
| `skills/library.py` | 17 个技能（I、π、T 和每个技能声明的效果）以及所有链，`MAIN_CHAINS` 是主链 |
| `skills/planner.py` | 符号规划器，只根据技能声明的效果生成链，分 moves 和 declared 两个模型 |
| `learning/data.py` | 收集训练数据：真实运行技能，记录 I' 和 T' 的样本 |
| `learning/models.py` | `TrueModel`（真实规则）和 `TreeModel`（决策树 I'、T'）。`TreeModel` 可以在运行中加样本，修法实验会用到 |
| `learning/report.py` | 打印 `TreeModel` 学到的规则和每个技能的准确率 |
| `diagnostics/label.py` | `label()` 用真实信息给每次运行打 L1–L4 标签，`label_runtime()` 只用 agent 能看到的信息得出症状 |
| `experiments/run.py` | 执行循环：技能和链怎么运行、记录哪些内容 |
| `experiments/stage0.py` | Stage 0 |
| `experiments/matrix.py` | 实验 1，衔接矩阵 |
| `experiments/predict.py` | 实验 2，矩阵预测和整条链对比 |
| `experiments/failures.py` | 实验 3，失败分布、H1/H2、验证条件 |
| `experiments/knobs.py` | 实验 4，每次改一个因素 |
| `experiments/runtime.py` | Handbook 第 1 部分，真实标签和运行时症状对比 |
| `experiments/l2_model.py` | L2 的公式，以及和已有运行结果的对比 |
| `experiments/fixes.py` | Handbook 第 2 部分，四种修法（probe、renew、backtrack、bridge） |
| `experiments/l4_conditions.py` | L4 在什么条件下占多数，只读已有数据，不新跑 |
| `analysis/plots.py` | 早期的画图计划，已经不用了，现在每个实验脚本自己画图 |
| `paper/figures.py` | 论文用的 5 张图和表 3、表 4（候选诊断与修复策略，以及它们在我们环境里的证据），按双栏尺寸画，输出到 `paper/figures/`（PDF 和 PNG）；只读已存的结果 |
| `conftest.py` | 让 pytest 找到项目根目录，每个测试都从 10×10 地图开始 |
| `requirements.txt` | 固定依赖版本（scikit-learn 1.2.2），同一个种子训练出的树完全一样 |

### 测试（`tests/`）

| 文件 | 测试内容 |
|---|---|
| `test_world.py` | 地图生成、动作、配方、耐久，同一个种子结果相同 |
| `test_skills.py` | 每个技能从 I 里的状态出发都能完成子目标；验证条件 |
| `test_planner.py` | 规划器生成的链合法且不冗余 |
| `test_learning.py` | 训练数据和决策树 |
| `test_label.py` | `label()` 和 `label_runtime()` 的各种情况 |
| `test_cli.py` | 命令行参数 |
| `test_stage0.py`、`test_matrix.py`、`test_predict.py`、`test_failures.py`、`test_knobs.py`、`test_runtime.py`、`test_l2_model.py`、`test_fixes.py`、`test_l4_conditions.py` | 每个实验脚本能跑通，结果能从 json 重建，以及各自的主要逻辑 |

---

## 6. 结果文件和图怎么读

`results/` 下每个文件夹对应一个实验。文件名里 `generated` 是世界 A，`generated+fail0.2` 是世界 B，带 `+map40x40` 的是 40×40 地图。表格里 true 是真实规则，n=5/20/50/200 是用对应次数训练的决策树。

### `results/stage0/`：Stage 0

每个世界一个 `.md`，只有表格。检查 2 看技能从真实 I 里出发能不能完成；另有一张表列出 I' 训练数据里成功和失败各多少；检查 1 是 I' 和真实 I 的一致率；检查 3 看 T' 是否在正确的时候停。每项都在 play、chain、random 三种起点上测。

世界 A 里检查 2 全是 1.00，说明真实 I 写得对。n=5 时有些技能的 I' 一致率只有 0.87 左右，因为训练数据里可能一次成功都没有；n ≥ 20 时，play 和 chain 起点上基本都是 1.00。random 起点不一样：`place_furnace` 的一致率从 n=5 到 n=200 都只有 0.43，`walk_to_workbench` 只有 0.49，因为随机起点大多是训练时没见过的状态。起点分布会改变单个技能的评估结果，这和实验 1–2 里 full 矩阵低估整条链是同一回事。

世界 B 里检查 2 不全是 1.00：`mine_stone` 在 play、chain、random 三种起点上是 0.91、0.93、0.87，`mine_coal` 是 0.95–0.96。耐久够技能开始，但几次采集落空，执行中途就会把耐久用完，这就是 L2 的来源（见 `results/l2/`）。

### `results/matrix/`：实验 1

每个世界一个 `.md`，只有表格。每一格是 P(B 成功 | A 成功)，分两个版本：full 是 proposal 里的版本，A 从真实 I 里的随机状态开始；chain 版里 A 从链条中实际遇到的状态开始。

数值越低说明这个交接越弱。full 版最弱的几格，都是随机起点缺了 B 需要的东西，比如没有镐或者工作台不在身边，而在真实的链条里，这些东西前面的技能已经准备好了。

### `results/predict/`：实验 2

`<世界>.md` 是表格，`<世界>.png` 是散点图。图里每个点是一条链，横轴是预测的成功率（矩阵格子连乘），纵轴是实际成功率。左列用 chain 版矩阵，右列用 full 版；每一行是一个模型（true、n=5、n=20、n=200）。点在虚线上说明预测准，在虚线上方说明预测偏低。蓝点是规划器生成的链，橙点是 v1 手写链。

chain 版的预测和实际基本一致，真实规则下平均误差是 0.000。full 版系统性偏低，平均低 0.27，18 条链里只有 10 条误差在 ±0.10 以内。chain 版的起点设计上接近链条的状态分布，但并不相同：它从同一族的所有链里混合抽样，前面那段链用真实的结束条件跑，只保留落在 A 真实 I 里的起点，用的也是另一批世界。所以它预测得准是实测结果，不是构造必然；但它的起点已经包含了更早技能留下的东西，所以也不能用它证明“只有相邻技能之间有依赖”。能下的结论是：两两交接的成功率取决于起点状态的分布，proposal 设计的 full 版从随机状态测，会系统性低估整条链。

### `results/failures/`：实验 3

有 `<世界>.md`、`<世界>.png` 和 `<世界>_l4.png` 三种文件。

`<世界>.png` 里每组柱子是同一个目标的链，比如 `moves/iron_pickaxe` 是所有做铁镐的链，每根柱子是一个模型。柱子高度是失败运行的百分比，颜色表示断点类型：L1 蓝、L2 橙、L2_detected 紫、L3_early 绿、L4 粉。细线是总失败率在种子之间的标准差。太小看不清的颜色段，数值写在柱子上方。世界 A 没有执行中的随机性，不可能出现 L2，所以图里没有 L2。

`<世界>_l4.png` 只画 L4，按链族（moves、v1）和模型分开，分成 detected 和 undetected 两种颜色。写着 no L4 in any run 的格子表示完全没有 L4。

md 里还有验证条件的结果、按链族和按断点位置统计的 H1、H2 的表、每个种子有没有学错，以及具体断在哪一个交接。

主要结果：真实规则下 L1、L3 都是 0，H2 成立（这一半是真实模型本身决定的）。H1 问的是失败里有多少是 L4，报告里的 “H1: share of failed runs per label, pooled” 表把一组链、所有种子的失败合起来算。按这张表，18 条主链：世界 A 真实规则和 n ≥ 20 时只有 0.13% 的运行失败，失败的 100% 是 L4，原因都是 `place_furnace` 有时要先挪个位置才能放下熔炉；n=5 时 19.3% 的运行失败，其中 L1 占 86.1%，L4 只占 0.5%；世界 B 真实规则下 8.8% 的运行失败，其中 L2 占 74.2%，L4 占 25.8%，几乎都是镐子磨损。按全部运行算，14 条 moves 链在世界 A n=5 时 L1 占 15.6%、L3_early 占 3.3%，在世界 B 真实规则下 L2 是 7.7%、L4 是 2.9%。n ≥ 20 时学到的规则和真实规则差不多。

### `results/knobs/`：实验 4

`knobs.md` 列出每个因素、每个取值下的成功率和各类标签的占比，图是 `knobs.png`。图的三列是三个因素：I' 的乐观程度（p_start 越大越悲观）、采集失败率、镐子耐久（越往右耐久越低，最左边的 no wear 是不磨损的对照）。上排是主链成功率，下排是 full 矩阵各格的平均值，每条线是一个模型。

悲观的 I' 主要影响 n=5，p_start 为 0.8 时成功率降到 12%。采集失败率和耐久对所有模型都有影响。不磨损时真实规则 100% 成功，说明 L2 和磨损 L4 都是磨损造成的，采集失败本身只是让 agent 多试一次。

### `results/l2/`：L2 公式和实测对比

`l2.md` 里有公式、P(L2 | d, k) 的表、每条链需要挖多少矿，以及预测和实测的对比。`l2.png` 左边是 L2，右边是磨损 L4。每个点是一条主链在一种设置下的结果，横轴是公式算出的值，纵轴是实测值，颜色区分设置（实验 2 的世界和实验 4 的各个设置）。世界 B 主实验（每条链 6000 次）里最大误差是 0.7 个百分点；实验 4 各设置（每条链 500 次）里最大误差是 3.2 个百分点，磨损 L4 在几条铁镐、铁剑链上偏低，最大低估 1.75 个百分点。表的最后一列逐条链检查实测值是否在 2 个二项标准误以内，只作描述：铁镐和铁剑两条链共用前缀，结果成对出现，有些事件 500 次里只出现 1 次，不能当成独立的统计检验。

### `results/runtime/`：Handbook 第 1 部分

每个世界一个 `.md`，是混淆表，没有图。第一张表每行是一个症状，格子是这个症状背后真实标签的分布。one label 为 100 表示这个症状只对应一种标签；same skill 表示出现症状的技能是不是真正出错的那个技能。第二张表反过来，列出每种真实标签以什么症状出现。脚本会逐次核对，确保这里的真实标签和实验 2 完全一致。

`refused_pickaxe_broken` 全部是 L4（磨损）。`stalled_pickaxe_broken` 大多是 L2，真实规则下 100%，n=200 时 99.6%，n=5 时 81%。`refused` 区分不开，世界 B n=200 时 L1 占 26%、L2_detected 占 24%、L4_detected 占 50%。L3_early 会表现为后面某个技能卡住：世界 A n=5 时 `stalled` 有 97% 是 L3_early，但出问题的是更早的技能，same skill 只有 3%，所以要往回找。

### `results/fixes/`：Handbook 第 2 部分

只有 `fixes.md`，分成世界 A、B 和主链、declared 链共四个部分。每部分有成功率表、每种修法修好了哪些标签（以及有没有把原本成功的运行弄坏），还有随运行次数变化的学习效果和每种修法的使用次数。

四种修法都由运行时症状触发，agent 看不到真实标签：

| 修法 | 针对 | 做法 |
|---|---|---|
| probe | L1 | I' 拒绝时强行试一次，把结果作为新样本加进 I' |
| renew | L2、磨损 L4 | 用 L2 公式估算风险，超过 5% 就先回工作台做一把新镐 |
| backtrack | L3_early | 卡住时回到前面的采集技能多采一个，再把后面重走一遍；只有证据确实可靠时，才把那次提前停下学成 T' 的反例 |
| bridge | 规划器出错导致的 L4 | 被拒绝时依次走到各个地方，直到 I' 同意开始 |

修前和修后的成功率：

- 世界 A n=5：79.0%，四种修法一起用后 90.6%。
- 世界 B：真实规则 91.8% → 100%；n=20 89.5% → 99.6%；n=200 90.7% → 99.4%；n=5 69.6% → 86.8%。
- declared 链，真实规则：11.1%，用 bridge 后 38.6%。

有一个副作用：世界 B n=5 时，renew 会让背包里有 2 把木镐，这是训练时没见过的状态，有几个种子的成功率因此略有下降。另外，backtrack 的学习规则改过两次，因为重走时碰巧重新做了镐子，或者碰巧路过工作台，都会被误当成 T' 停早的证据。详细说明在 `experiments/fixes.py` 开头。

这些数字要带着限定看。修法是在开发它们的同一批种子上测的，没有换新种子再确认，所以可能偏乐观。修法也用了不少领域知识：renew 知道真实的采集失败率，backtrack 知道哪些技能是采集技能，bridge 按固定顺序试几个行走技能。所以它们是“已知技能结构时、针对具体机制的修复”，不是通用的诊断算法。

### `results/l4/`：L4 占多数的条件

有 `l4.md` 和 `l4.png`。图左边是世界 A，右边是世界 B；每边左组是主链，右组是 declared 链；每根柱子是一个模型，颜色是断点类型，高度是失败运行的百分比。L2_detected 和 L2 分开画（紫色）。这组对比是受控的：declared 链来自一个不知道采集会移动人的规划器模型，会系统性地漏掉“走回去”，所以它说明的是“规划器模型设错会造成 L4”，不是自然情况下 L4 有多常见。

L4 在两种情况下会变多。第一种是链条设计者对技能效果的假设错了：真实规则下，declared 链在世界 A 有 89%、在世界 B 有 80% 的运行断在 L4，主链只有 0–2.4%。第二种是技能共用一种会随机消耗的资源，也就是镐子耐久：耐久从 10 降到 7 时，L4 从 2.4% 升到 17.8%，但 L2 涨得更快。只有个别链在耐久 7 时 100% 断在 L4，这些链连着挖石头和煤，中间没有换镐。

### `results/v1/`：旧世界的结果

v1 世界（git tag `v1-world`）上的 Stage 0 和实验 1–3，只作为记录保留，论文里不用。

---

## 7. 目前的结论

1. 验证条件通过：真实规则、没有随机性时，18 条主链全部成功。`v1/iron_pickaxe` 没通过，单独报告。
2. H2 成立，但前一半是定义决定的：真实规则下 I' 和 T' 就是真实的 I 和 T，所以 L1 和 L3 不可能发生，换成 proposal 的分类也一样。真正验证到的是 L4 仍然存在，量很小：世界 A 0.2%（放熔炉时多走一段），世界 B 2.9%（几乎都是镐子磨损）。
3. H1 中“大多数失败是 L4”的预测只在部分条件下得到支持，按合并计算的失败占比：没有执行随机性、规则学对时，失败极少，失败的 100% 是 L4，只来自放熔炉时多走一段这一个原因；数据少时失败以 L1 为主（世界 A n=5 占 86%，世界 B n=5 占 75%）；执行有随机性时，真实规则和 n=200 下 L2 过半（74%、60%），n=20 时 L2 是最大的一类（47%）。H1 的另一个预测（两两交接能预测整条链）见第 4 条。按全部运行算，主链很少断在交接处。另外两种 L4 占多数的情况是我们构造的：规划器用了错误的技能效果模型（declared 链 80–89%，这是受控对比，不是自然情况下的比例）；几个技能共用一把会磨损的镐子时，个别链在耐久 7 时 100% 断在 L4。
4. proposal 设计的矩阵（full 版，从随机起点测）预测不了整条链，真实规则下平均低估 0.23–0.27。chain 版（起点设计上接近链条的状态分布）几乎完全准；吻合程度是实测的，但它的起点已经包含更早技能留下的东西，所以不能证明只有相邻依赖。能下的结论是：两两交接的成功率取决于起点状态的分布。
5. n=5 时结果很不稳定，n ≥ 20 时和真实规则差不多。
6. L2 有精确的公式，和实测结果吻合。L2 和磨损 L4 是同一个原因，只是镐子用完的时间不同，所以 L1–L4 标的是失败发生在哪里，不一定是失败的原因。
7. 运行时只能认出一部分断点。镐子坏掉的两种症状各自只对应一种标签；被拒绝的情况区分不开；L3_early 表现为后面的技能卡住，要往回找原因。
8. 四种修法都有效果，但只在已知技能结构时成立。全部修法一起用时，世界 B 主链 n=20 从 89.5% 到 99.6%，n=200 从 90.7% 到 99.4%，n=5 从 69.6% 到 86.8%，但 n=5 种子之间的标准差还有 27.7 个百分点；declared 链最好只到 38.6%。修法是在开发它们的同一批种子上测的，可能偏乐观。

写结论时要注意，世界是我们自己设计的，各类断点的比例会随设计改变，所以要写“在我们构建的世界和技能中……”。多写换了条件也成立的规律（比如数据量增加时 L1 下降，L4 基本不变），以及同一个世界里修前修后的对比。v1 是试跑。v2 的环境、阈值和决策树超参数在最终运行前冻结（世界 B 的采集失败率 0.2 是根据试跑选的），之后没有为了让某类断点变多或变少去调。实验 4 的不磨损对照是第一轮跑完后加的；修法是在同一批种子上边做边改的。论文里要照实写。

---

## 8. 进度

已完成：世界 v2、17 个技能、规划器、决策树学习、真实标签和运行时症状、Stage 0、实验 1–4、L2 公式、Handbook 两部分、L4 条件报告，20×20 和 40×40 两种地图都跑过，全部测试通过。

还没做：

- 写论文（8 页双栏）。每节写什么、占几页、用哪些图表和数字，见 [docs/paper_outline.md](docs/paper_outline.md)。
- 可选：论文的图 1（系统示意图）、Handbook 总表、按双栏尺寸重画各张图。
- 可选：40×40 上的 runtime 实验，世界 A 上的乐观/悲观设置。

---

## 9. 参考文献

- Sutton, Precup & Singh (1999). Between MDPs and semi-MDPs: A framework for temporal abstraction in reinforcement learning. *Artificial Intelligence*.
- Konidaris & Barto (2009). Skill discovery in continuous reinforcement learning domains using skill chaining. *NeurIPS*.
- Konidaris, Kaelbling & Lozano-Perez (2018). From skills to symbols: Learning symbolic representations for abstract high-level planning. *JAIR*.
- Konidaris (2019). On the necessity of abstraction. *Current Opinion in Behavioral Sciences*.
- Bagaria, Senthil, Slivinski & Konidaris (2021). Robustly learning composable options in deep reinforcement learning. *IJCAI*.
- Hafner (2021). Benchmarking the spectrum of agent capabilities (Crafter). *ICLR 2022*.
- Kaelbling & Lozano-Perez. Rationally Engineering Rational Robots.

提交前要逐条核对出处和年份。

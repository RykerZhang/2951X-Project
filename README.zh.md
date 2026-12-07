# skill-chains：技能链在哪里断？

CSCI 2951X 期末项目。这份文档写给组里每一个人，内容依次是：我们研究什么、核心概念、世界和技能、怎么运行、**每个文件是干什么的**、**每个结果文件和每张图是什么、怎么读**、主要结论和进度。英文版见 [README.md](README.md)。

> 一句话：我们搭了一个简化版 Crafter 的小游戏世界，让写好的技能按固定顺序接力完成任务（比如“做一把铁镐”），然后看接力在哪一棒、因为什么掉了棒，agent 自己能不能看出来，以及该怎么修。

---

## 1. 我们研究什么

### 1.1 一个例子

任务是“做一把石镐”，技能按顺序接力：

```
get_wood → place_workbench → make_wood_pickaxe → mine_stone → walk_to_workbench → make_stone_pickaxe
```

每个技能单独测试都没问题：
- `mine_stone` 的任务是“背包里有够用的石头”，它会自己走到矿区去挖，挖够了就停
- `make_stone_pickaxe` 只要有 1 木头、1 石头、工作台在身边（3×3 范围内），每次都能做成

但如果链条里少了 `walk_to_workbench` 这一步，就会断：`mine_stone` 正确地结束在矿区，可工作台在基地，`make_stone_pickaxe` 开始不了。

**两个技能各自都没错，是交接的地方断了。** 这就是我们研究的东西。实验里的“declared 链”（第 3.4 节）就是这样断的。

### 1.2 研究问题、假设和实验（和 proposal 一致）

研究问题：固定顺序的技能链失败时，失败出在哪一类交接（L1–L4）？只看两两交接能不能预测整条链？agent 运行时能不能认出是哪一类？每一类该怎么修？

- **H1**：大多数失败是 L4（交接不匹配），而且两两交接的成功率能预测整条链
- **H2**：换成真实规则后，L1 和 L3 消失，但 L4 仍然存在

| 实验 | 回答什么 | 代码 |
|---|---|---|
| Stage 0 | 学到的规则 I'、T' 单独看准不准；技能从合法状态出发能不能完成 | `experiments/stage0.py` |
| 实验 1 | 衔接矩阵：A 做完之后 B 成功的概率 | `experiments/matrix.py` |
| 实验 2 | 用矩阵相乘预测整条链，和真实跑的结果比 | `experiments/predict.py` |
| 实验 3 | 整条链失败时，各类断点各占多少（检验 H1、H2） | `experiments/failures.py` |
| 实验 4 | 一次只改一个因素（数据量、乐观/悲观、随机性），看失败怎么变 | `experiments/knobs.py` |
| Handbook 第 1 部分 | agent 只看现象，能不能认出断点类型 | `experiments/runtime.py` |
| Handbook 第 2 部分 | 每类断点的修法，修完好了多少 | `experiments/fixes.py` |
| L2 的形式化说明 | 老师批注要的：执行中途失败的概率公式 | `experiments/l2_model.py` |
| L4 什么时候占多数 | 只用已有数据，单独报告 | `experiments/l4_conditions.py` |

### 1.3 我们不研究什么

- **不研究怎么选技能**：链条顺序是事先定好的，执行时控制器不做任何决定
- **不用 LLM**。规划器（`skills/planner.py`）只在实验前离线生成链条，执行时不参与
- **不研究怎么学技能本身**：技能的动作是写好的脚本，只学“什么时候能开始”（I'）和“什么时候算完成”（T'）

---

## 2. 核心概念

### 2.1 技能就是 option

每个技能是一个 option，由三部分组成：

| 部分 | 意思 | 例子（`make_stone_pickaxe`） |
|---|---|---|
| **I**：启动条件 | 在哪些状态下能开始 | 有 1 木头和 1 石头，工作台在身边 |
| **π**：动作脚本 | 每一步做什么 | 原地合成 |
| **T**：结束条件（子目标） | 什么时候算完成 | 背包里有石镐 |

**真实规则**是我们写在代码里的 I、T。**学到的规则** I'、T' 是决策树（`learning/models.py` 的 `TreeModel`），只能看状态的特征 f(s)：背包、耐久、所在区域、身边有没有工作台/熔炉。

- 每个技能用 n 次真实运行来训练，n = 5 / 20 / 50 / 200（数据量）。训练状态由 agent 先按链条玩到要用这个技能的地方，再随机绕几步得到（`learning/data.py` 的 "play"）
- 能开始：I' 估计的成功概率 ≥ 0.5；算完成：T' 估计 ≥ 0.5
- “true” 指用真实的 I、T，相当于学得完美

### 2.2 四类断点（每次失败只记一个，记最先出现的那个）

```
上一个技能结束 ─L4/L1─▶ A 启动 ─L2─▶ A 执行 ─L3─▶ A 结束 ─L4/L1─▶ B 启动 ...
```

| 标签 | 白话 | 本项目里的例子 |
|---|---|---|
| **L1** 判断错了（太悲观） | 状态其实能开始，学到的 I' 却说不能，链条白白卡住 | n=5 的树没见过成功的例子，学成“永远不能开始” |
| **L2** 执行中失败 | 在真实 I 里开始，执行到一半失败 | 挖石头途中镐子耐久用完了 |
| **L3_early** 停早 | T' 说“完成了”，其实子目标没达成 | 只挖了 1 块铁就说够了，后面做铁镐时缺铁 |
| **L3_late** 停晚 | 子目标早达成了，T' 却不让停 | 我们的世界里没有出现过 |
| **L4** 交接不匹配 | 上一个技能正确结束，但它留下的状态不在下一个技能的真实 I 里 | 挖完石头人在矿区，下一步做石镐需要工作台在身边 |

L4 的子标签：
- **L4_detected（已察觉）**：I' 也说“不能开始”，agent 知道自己卡住了
- **L4_undetected（未察觉）**：I' 误判“能开始”，技能一启动就失败。proposal 里的“乐观的 L1”就是这个，所以表格里另有一列 **L1_proposal = L1 + L4_undetected**
- **L4_worn_out（镐子磨损）**：只因为镐子耐久不够，下一个挖矿技能开始不了

L2 也有 **L2_detected**：状态在真实 I 里但这次注定失败，I' 拒绝了开始。

判定代码：`diagnostics/label.py` 的 `label()`，它用模拟器的真实信息（真实的 I、T、执行结果）。

### 2.3 L2 的公式（老师批注要的形式化说明）

世界里唯一的随机来源是：每次采集有概率 p 失败；每次挖矿（不管成功与否）消耗 1 点镐子耐久，新镐子耐久 D，做任何镐子都会把耐久恢复到 D。一个还需要 k 个矿的挖矿技能，从耐久 d（d ≥ k，即在 I 里）开始：

    P(L2 | d, k) = P(Binomial(d, 1 − p) < k)

成功时用掉的次数服从截断在 d 的负二项分布，剩下的耐久就是下一个挖矿技能的起点。剩下的不够它的 k，就是 **L4_worn_out**。所以 **L2 和磨损造成的 L4 是同一个原因（镐子用完），只是用完的时间不同**：在技能执行中用完是 L2，在两个技能之间用完是 L4。沿着链条做马尔可夫链，就能精确算出每一步的 P(L2)、P(L4) 和整条链的成功率。代码和验证在 `experiments/l2_model.py`。

### 2.4 运行时的“症状”（agent 能看到什么）

agent 看不到真实的 I、T 和标签，只能看到：每个技能开始和结束时的 f(s)、I' 有没有让它开始、T' 有没有触发、某个动作有没有生效，以及自己的目标。`label_runtime()`（`diagnostics/label.py`）只用这些信息给出症状：

| 症状 | agent 看到的 | 按规则可能对应的标签 | 实测里主要是 |
|---|---|---|---|
| `ok` | 每个 T' 都触发了，目标物品在背包里 | ok、L3_early、L4 | 100% ok |
| `refused_first` | 第一个技能就被 I' 拒绝 | L1、L2 | 没出现过 |
| `refused_pickaxe_broken` | 挖矿技能被拒绝，耐久是 0 | L4、L1、L2、L3 | 100% L4（磨损） |
| `refused` | 其他技能被 I' 拒绝 | L1、L2、L3、L4 | L1、L2_detected、L4_detected 混在一起 |
| `stalled_pickaxe_broken` | 挖矿技能一直没触发 T'，结束时耐久 0 | L2、L3、L4、other | 大多是 L2（真实规则 100%，n=200 99.6%，n=5 81%，其余是未察觉的 L4） |
| `stalled` | 技能一直没触发 T'（步数用完） | L2、L3、L4、other | 世界 A n=5：97% 是 L3_early（更早的技能停早了） |
| `goal_missing` | T' 都触发了，目标却不在背包里 | L3_early、L4 | 没出现过 |

---

## 3. 世界、技能和链

### 3.1 世界（`env/world.py`）

简化版的 Crafter 科技树（Hafner 2021）。地图从西到东分三个区域：森林 | 基地 | 矿区。

- **物品**：木头、石头、煤、铁；木/石/铁镐；木/石/铁剑；工作台、熔炉（工作台和熔炉是放在地上的“站点”，不是背包里的东西）
- **配方**（数量和 Crafter 一样）：工作台 ← 2 木头；熔炉 ← 4 石头；木镐/木剑 ← 1 木头；石镐/石剑 ← 1 木头 + 1 石头；铁镐/铁剑 ← 1 木头 + 1 煤 + 1 铁（要工作台和熔炉都在身边）
- **采集**：树 → 木头（不用工具）；石头、煤要木镐以上；铁要石镐以上。每个格子采一次就没了。挖矿消耗镐子耐久
- **行走**：只能走空地，树、石头、矿和站点都会挡路
- **地图**：主实验用 20×20；额外实验用 40×40；10×10 只用于单元测试。每个世界都保证能完成整棵科技树，资源一定够、一定走得到
- 和 Crafter 的差别都写在 `env/world.py` 开头（没有朝向、没有怪物和钻石、所有镐子共用一个耐久，等等）
- 完整规格（地图生成、配方、动作、16 个特征、每个技能的 I 和 T、所有链、每类断点的实测来源）见 [docs/spec.md](docs/spec.md)

### 3.2 世界条件

| 名字 | 设置 | 用途 | 结果文件名里的标记 |
|---|---|---|---|
| 验证条件 | 固定地图，没有随机性 | 真实规则下每条主链都应该成功；失败说明有 bug | — |
| **世界 A** | 每局新生成地图（位置随机），没有采集失败和磨损 | 主结果：只有“位置随机”和“学习误差” | `generated` |
| **世界 B** | 世界 A + 采集失败率 0.2，镐子耐久 10 | 主结果：再加上执行中的随机性 | `generated+fail0.2` |
| 40×40 | 世界 A / B 换成 40×40 大地图 | 额外实验：地图变大结论变不变 | `...+map40x40` |
| 实验 4 的基准 | 就是世界 B | 每次只改一个因素 | — |

### 3.3 技能（`skills/library.py`，17 个）

| 类型 | 技能 |
|---|---|
| 行走 | `walk_to_forest`、`walk_to_base`、`walk_to_mine`、`walk_to_workbench`、`walk_to_furnace` |
| 采集 | `get_wood`、`mine_stone`、`mine_coal`、`mine_iron`（自己走到最近的资源，采够整棵科技树要的量） |
| 放置 | `place_workbench`、`place_furnace` |
| 合成 | `make_wood_pickaxe`、`make_stone_pickaxe`、`make_iron_pickaxe`、`make_wood_sword`、`make_stone_sword`、`make_iron_sword`（原地合成，不走动） |

约定：每个技能只保证自己的子目标，不知道前后接的是谁；**绝不为了制造或避免某类断点去改技能**。

### 3.4 链

| 链 | 数量 | 从哪来 | 用在哪 |
|---|---|---|---|
| **主链**（`MAIN_CHAINS`） | 18 | 14 条 `moves/...`：规划器知道“采集技能会让人走动”，为每个目标生成的链（铁镐、铁剑各 4 条，其余各 1 条）；4 条 `v1/...`：旧世界手写的链 | 所有主结果 |
| `v1/iron_pickaxe` | 1 | 手写 | 没通过验证条件（无随机性时也断在 L4），单独报告 |
| **declared 链** | 36 | 规划器的另一个模型：以为“采集后人还在原地”，这个假设是错的 | 只用在修法实验和“L4 什么时候占多数” |

### 3.5 种子和次数

- 主结果（Stage 0、实验 1–3、Handbook 第 1 部分）：30 个种子，每条链每个种子跑 200 次
- 实验 4 和修法：10 个种子（proposal 的数量），每条链 50 次
- 所有表格都是“种子之间的均值 ± 标准差”。n=5 的标准差很大不是噪声：有的种子的树学错了一条规则，有的没学错

---

## 4. 怎么运行

```bash
pip install -r requirements.txt
```

```bash
python -m pytest -q
```

完整复现（世界 B 加 `--collect-fail 0.2`，40×40 再加 `--map 40x40`；`--workers` 设成 CPU 核数）：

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

顺序有依赖：`matrix` → `predict` → `failures`；`l2_model` 要在 `predict` 和 `knobs` 之后；`l4_conditions` 要在 `fixes` 和 `knobs` 之后。原始数字存在 `results/**/*.json`（太大，不进 git，用同样的命令能精确重建）；只想重写 md 和图时，大部分脚本支持 `--resummarize`。

---

## 5. 每个文件是干什么的

### 代码

| 文件 | 作用 |
|---|---|
| `env/world.py` | 世界：地图生成、状态、三个基本动作（走、采集、合成/放置）、随机性旋钮、特征 f(s) |
| `env/cli.py` | 所有脚本共用的世界参数（`--map`、`--layout`、`--collect-fail`、`--durability`），保证同样的参数造出同样的世界 |
| `skills/library.py` | 17 个技能（I、π、T，以及每个技能“声明”的效果）和所有链；`MAIN_CHAINS` 是主链 |
| `skills/planner.py` | 符号规划器：只根据技能声明的效果生成链，有 "moves" 和 "declared" 两个模型 |
| `learning/data.py` | 收集训练数据：真实运行技能，记录 I' 和 T' 的样本 |
| `learning/models.py` | `TrueModel`（真实规则）、`TreeModel`（决策树 I'、T'；可以边执行边加样本，修法实验要用） |
| `learning/report.py` | 打印一个 `TreeModel` 学到的规则和每个技能的准确率 |
| `diagnostics/label.py` | `label()`：用真实信息给每次运行打 L1–L4 标签；`label_runtime()`：只用 agent 能看到的信息给出症状 |
| `experiments/run.py` | 执行循环：一个技能怎么跑、一条链怎么跑、记录什么 |
| `experiments/stage0.py` | Stage 0 |
| `experiments/matrix.py` | 实验 1：衔接矩阵 |
| `experiments/predict.py` | 实验 2：矩阵预测 vs 整条链 |
| `experiments/failures.py` | 实验 3：失败分布、H1/H2、验证条件 |
| `experiments/knobs.py` | 实验 4：一次改一个因素 |
| `experiments/runtime.py` | Handbook 第 1 部分：真实标签 vs 运行时症状 |
| `experiments/l2_model.py` | L2 的公式，以及和已存运行结果的对比 |
| `experiments/fixes.py` | Handbook 第 2 部分：四种修法（probe、renew、backtrack、bridge） |
| `experiments/l4_conditions.py` | L4 在什么条件下占多数（不新跑，只读已有数据） |
| `analysis/plots.py` | 早期的画图计划，已经不用了：现在每个实验脚本自己出图 |
| `conftest.py` | 让 pytest 找到项目根目录，并让每个测试都从 10×10 测试地图开始 |
| `requirements.txt` | 固定版本（scikit-learn 1.2.2），保证同一个种子训练出完全一样的树 |

### 测试（`tests/`）

| 文件 | 测什么 |
|---|---|
| `test_world.py` | 地图生成、动作、配方、耐久、同一个种子结果一样 |
| `test_skills.py` | 每个技能从 I 里的状态出发都能完成子目标；验证条件 |
| `test_planner.py` | 规划器生成的链合法、不冗余 |
| `test_learning.py` | 训练数据和决策树 |
| `test_label.py` | `label()` 和 `label_runtime()` 的各种情况 |
| `test_cli.py` | 命令行参数 |
| `test_stage0.py`、`test_matrix.py`、`test_predict.py`、`test_failures.py`、`test_knobs.py`、`test_runtime.py`、`test_l2_model.py`、`test_fixes.py`、`test_l4_conditions.py` | 每个实验脚本能跑通、结果能从 json 重建，以及各自的关键逻辑 |

---

## 6. 结果：每个文件、每张图是什么，怎么读

`results/` 下面每个文件夹对应一个实验。文件名里的 `generated` = 世界 A，`generated+fail0.2` = 世界 B，`+map40x40` = 40×40 大地图。表格里 “true” 是真实规则，“n=5/20/50/200” 是用多少次运行训练出来的决策树。

### `results/stage0/`：学到的规则准不准（Stage 0）

- **文件**：每个世界一个 `.md`（只有表格，没有图）
- **内容**：检查 2，技能从真实 I 里出发能不能完成；I' 的训练数据里成功/失败各多少；检查 1，I' 和真实 I 的一致率；检查 3，T' 是否在对的时候停。每项都在三种起点分布上测（play / chain / random）
- **怎么读**：检查 2 在世界 A 全是 1.00，说明真实 I 写得准，没有 bug。n=5 时有些技能的 I' 只有 0.87 左右的一致率（训练数据里可能没有一次成功），n ≥ 20 基本是 1.00

### `results/matrix/`：衔接矩阵（实验 1）

- **文件**：每个世界一个 `.md`（只有表格）
- **内容**：每一格是 P(B 成功 | A 成功)。有两个版本：**full**（proposal 的版本：A 从“真实 I 里的随机状态”开始）和 **chain**（A 从链条里真正遇到的状态开始）
- **怎么读**：数值越低，这个交接越弱。full 版本里最弱的格子都是“随机起点缺了 B 需要的东西”（比如没有镐、工作台不在身边），而真实链条里前面的技能已经准备好了这些

### `results/predict/`：两两交接能不能预测整条链（实验 2）

- **文件**：`<世界>.md`（表格），`<世界>.png`（散点图）
- **图怎么读**：每个点是一条链。横轴是预测的成功率（矩阵格子连乘），纵轴是真实跑出来的成功率。左列用 chain 版矩阵，右列用 full 版矩阵；每一行是一个模型（true、n=5、n=20、n=200）。点落在虚线上 = 预测准确；在虚线上方 = 预测偏低。蓝点是规划器生成的链，橙点是手写的 v1 链
- **结论**：chain 版几乎完全准（真实规则下平均误差 0.000）；full 版系统性偏低（平均低 0.27，18 条里只有 10 条误差在 ±0.10 内）。也就是说：**两两交接能预测整条链，前提是交接要在链条里真正遇到的状态下测**；从随机状态测会低估

### `results/failures/`：整条链断在哪（实验 3，检验 H1、H2）

- **文件**：`<世界>.md`（表格），`<世界>.png`，`<世界>_l4.png`
- **`<世界>.png` 怎么读**：每组柱子是一类目标的链（比如 `moves/iron_pickaxe` 是所有做铁镐的链），每根柱子是一个模型。柱子高度 = 失败运行的百分比，颜色 = 断点类型（L1 蓝、L2 橙、L3_early 绿、L4 粉）。细线是总失败率在种子间的标准差；太小看不清的颜色段，会把数值写在柱子上方。世界 A 的图里没有 L2，因为世界 A 没有执行中的随机性，L2 不可能出现
- **`<世界>_l4.png` 怎么读**：只看 L4，按链族（moves、v1）和模型分开，分成已察觉 / 未察觉两种颜色。“no L4 in any run” 表示那一格完全没有 L4
- **md 里还有**：验证条件的结果、H1 按链族和按“不同断点”统计、H2 表、每个种子是否学错、具体断在哪一个交接
- **结论**：
  - **H2 成立**：真实规则下 L1、L3 都是 0
  - **H1 在主链上不成立**：世界 A 真实规则下只有 0.2% 的运行失败（全是 L4，来自 `place_furnace` 放熔炉时偶尔要挪位置）；n=5 的失败主要是 L1（15.6% 的运行）和 L3_early（3.3%）。世界 B 的失败主要是 L2（7.7%），L4 只有 2.9%，而且几乎全是镐子磨损
  - n ≥ 20 时学到的规则几乎和真实规则一样好

### `results/knobs/`：一次改一个因素（实验 4）

- **文件**：`knobs.md`（每个因素、每个设置的成功率和各类标签占比），`knobs.png`
- **图怎么读**：三列是三个因素：I' 的乐观程度（p_start 越大越悲观）、采集失败率、镐子耐久（越往右耐久越低，最左边 “no wear” 是不磨损的对照）。上排纵轴是主链成功率，下排是 full 矩阵格子的平均值。每条线是一个模型
- **结论**：
  - 悲观的 I' 主要伤 n=5（p_start 0.8 时成功率跌到 12%）
  - 采集失败率和耐久对所有模型都有影响
  - 不磨损时真实规则 100% 成功：**L2 和磨损 L4 完全来自磨损**，采集失败本身只是多试一次

### `results/l2/`：L2 公式 vs 实测

- **文件**：`l2.md`（公式、P(L2 | d, k) 表、每条链的需求、预测 vs 实测），`l2.png`
- **图怎么读**：左图是 L2，右图是磨损 L4。每个点是“一条主链 × 一种设置”，横轴是公式算出来的，纵轴是实际跑出来的，颜色是设置（实验 2 的世界、实验 4 的各个设置）。点都在虚线上 = 公式准确
- **结论**：所有设置都在 2 个标准误以内吻合，L2 有了精确的形式化解释

### `results/runtime/`：agent 能不能认出断点（Handbook 第 1 部分）

- **文件**：每个世界一个 `.md`（混淆表，没有图）
- **表怎么读**：每行是一个症状，格子是“这个症状背后的真实标签分布”；“one label” = 100 表示这个症状能唯一确定标签；“same skill” = 症状出现的技能是不是就是出错的技能。第二张表反过来读：每个真实标签以什么症状出现。脚本会逐次核对，保证这里的真实标签和实验 2 完全一样
- **结论**：
  - `refused_pickaxe_broken` → 100% 是 L4（磨损）
  - `stalled_pickaxe_broken` → 大多是 L2（真实规则 100%，n=200 99.6%，n=5 81%）
  - `refused` 有歧义（世界 B n=200：L1 26%、L2_detected 24%、L4_detected 50%）
  - L3_early 会以**后面某个技能卡住**的形式出现（世界 A n=5 的 `stalled` 有 97% 是 L3_early），但出问题的是更早的技能（same skill 只有 3%），所以要“往回找”

### `results/fixes/`：修法有没有用（Handbook 第 2 部分）

- **文件**：`fixes.md`（没有图）。四个部分：世界 A/B × 主链/declared 链。每部分有成功率表、每种修法修好了哪些标签（以及有没有把原来成功的运行搞坏）、随运行次数的学习效果和修法使用次数
- **四种修法**（都由运行时症状触发，agent 看不到真实标签）：

| 修法 | 针对 | 做法 |
|---|---|---|
| probe（试探） | L1 | I' 拒绝时硬试一次，结果作为新样本补进 I' |
| renew（换镐） | L2、磨损 L4 | 用 L2 公式算风险，风险 > 5% 就先回工作台做一把新镐 |
| backtrack（回头补） | L3_early | 卡住时回到前面的采集技能多采一个，再重走一遍；只有证据干净时才把那次“停早”学成 T' 的反例 |
| bridge（衔接） | 规划器错导致的 L4 | 被拒绝时依次试走到各个地方，直到 I' 同意 |

- **结论**（成功率，修前 → 修后）：
  - 世界 A n=5：79.0% → 全部修法 90.6%
  - 世界 B：真实规则 91.8% → 100%；n=20 89.5% → 99.6%；n=200 90.7% → 99.4%；n=5 69.6% → 86.8%
  - declared 链（真实规则）：11.1% → bridge 38.6%
  - 唯一的副作用：世界 B n=5 时换镐会让背包里出现训练时没见过的 2 把木镐，有几个种子略降
  - 教训：从修复中学习要防止错误归因（回头补的学习规则为此修过两次，见 `experiments/fixes.py` 开头）

### `results/l4/`：L4 什么时候占多数（只用已有数据）

- **文件**：`l4.md`，`l4.png`
- **图怎么读**：左边世界 A，右边世界 B。每边左组是主链，右组是 declared 链，每根柱子是一个模型，颜色是断点类型，高度是失败运行的百分比
- **结论**：
  1. **链条设计者对技能效果的假设错了**：declared 链在真实规则下 89%（世界 A）/ 80%（世界 B）的运行断在 L4，主链只有 0–2.4%
  2. **共用资源随机消耗**（镐子磨损）：耐久从 10 降到 7，L4 从 2.4% 升到 17.8%，但 L2 涨得更快；只有个别链（石头和煤连着挖、中间不换镐）在耐久 7 时 100% 断在 L4

### `results/v1/`：旧世界的结果

v1 世界（git tag `v1-world`）上的 Stage 0 和实验 1–3，只留作记录，论文不用。

---

## 7. 主要结论（一页版）

1. **验证条件通过**：真实规则、没有随机性时，18 条主链全部成功（`v1/iron_pickaxe` 没通过，单独报告）
2. **H2 成立**：真实规则下 L1 和 L3 消失；剩下的是 L4（世界 A，0.2%）和镐子磨损造成的 L2 / L4（世界 B）
3. **H1 在主链上不成立**：L4 不是最常见的断点。学习误差主要造成 L1 和 L3_early，执行随机性主要造成 L2。L4 只在“链条设计者对技能效果的假设错了”时占多数（declared 链 80–89%）
4. **两两交接能预测整条链，但要在链条里的状态下测**：chain 版矩阵几乎完全准，full 版（随机起点）平均低估 0.27
5. **数据量**：n=5 很不稳定，n ≥ 20 基本和真实规则一样
6. **L2 有精确公式**，并且和实测吻合
7. **运行时能认出一部分**：镐子坏了的两种症状能唯一确定标签；“被拒绝”有歧义；L3_early 表现为后面卡住，要往回找
8. **四种修法都有效**：全部修法下世界 B 的 n ≥ 20 接近 100%；bridge 能修好一部分设计错误的链

**写结论时注意**：世界是我们自己设计的，比例会随设计变化。要写“**在我们构建的世界和技能中**……”，并优先写换了条件也不变的规律（比如“数据量增加，L1 下降，L4 基本不变”）和同一个世界里修前修后的对比。所有旋钮和阈值都在看结果之前定好，没有为了让某类断点变多或变少去调。

---

## 8. 进度

**已完成**：世界 v2、17 个技能、规划器、决策树学习、标签（真实 + 运行时）、Stage 0、实验 1–4、L2 公式、Handbook 两部分、L4 条件报告；20×20 和 40×40 两种地图；全部测试通过。

**还没做**：
- 写论文（8 页双栏）：每节写什么、多少页、用哪张图表、关键数字，见 [docs/paper_outline.md](docs/paper_outline.md)
- 可选：论文图 1（系统总览图）、Handbook 汇总表、按双栏尺寸重画图
- 可选：40×40 的 runtime 实验；世界 A 上的乐观/悲观设置

---

## 9. 参考文献

- Sutton, Precup & Singh (1999). Between MDPs and semi-MDPs: A framework for temporal abstraction in reinforcement learning. *Artificial Intelligence*.
- Konidaris & Barto (2009). Skill discovery in continuous reinforcement learning domains using skill chaining. *NeurIPS*.
- Konidaris, Kaelbling & Lozano-Perez (2018). From skills to symbols: Learning symbolic representations for abstract high-level planning. *JAIR*.
- Konidaris (2019). On the necessity of abstraction. *Current Opinion in Behavioral Sciences*.
- Bagaria, Senthil, Slivinski & Konidaris (2021). Robustly learning composable options in deep reinforcement learning. *IJCAI*.
- Hafner (2021). Benchmarking the spectrum of agent capabilities (Crafter). *ICLR 2022*.
- Kaelbling & Lozano-Perez. Rationally Engineering Rational Robots.

提交前请逐条核对出处和年份。

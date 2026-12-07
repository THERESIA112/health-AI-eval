# 开源评测项目速览清单（health_AI_eval 专用）

> 用途：做项目时抽空速览，**不打断主线**。
> 关联：[README](../README.md) · [PLAN](../PLAN.md)

## 0. 怎么用这份清单

1. **在线速览优先**：每个项目 20–30 分钟，只读 README / docs 的关键页面，不 clone、不读源码。
2. **带着 3 个问题看**：它解决什么问题？我借鉴什么？我明确不采用什么？
3. **只记 3 行笔记**（见 §8）。没读完不记。
4. **主线没跑通之前**，只看 §2 里标 A 的项目，单次不超过 30 分钟。

---

## 1. 必须性分级（先看这里）

| 级别 | 含义 | 项目 |
|---|---|---|
| **A 必须看** | 不看会犯评测领域典型错误；面试高频 | lm-evaluation-harness、promptfoo、Ragas 或 DeepEval |
| **B 强烈建议** | 直接决定你的指标维度和评分结构质量 | HealthBench、HELM、HarmBench |
| **C 可选** | 面试加分、开阔框架视角 | OpenCompass、OpenAI evals、Inspect、Lighteval、AlpacaEval |
| **D 按需查** | 数据集与用例来源 | C-Eval、CMB、MedBench、MedQA、MedMCQA |

---

## 2. A 级：必须看

### 2.1 EleutherAI / lm-evaluation-harness

- **地址**：https://github.com/EleutherAI/lm-evaluation-harness
- **先看**：README → `docs/task_guide.md` → `docs/interface.md` → 任意一份 results JSON
- **只取**：task 定义（prompt 模板 / few-shot / 目标答案 / metric 聚合）；results 里的模型参数、seed、样本量、时间戳
- **预算**：1.5h（可拆两次）
- **用在哪**：Day 3–4（数据集 schema + 指标聚合）
- **价值与意义**：
  - 它是开源评测的**事实标准**，定义了"什么算一个评测任务"（task = 数据集 + prompt 模板 + few-shot + 指标聚合）。你的 schema 照它的抽象来设计，不会缺字段。
  - 结果 JSON 的字段（模型、参数、seed、版本、样本量、时间戳）就是"可复现评测"的最小集合——你的报告里没有这些，结论就无法被人验证。
  - 面试必问：task / few-shot / metric 怎么聚合 / 缓存与可复现。
- **必须性**：★★★★★ 不参考它，你的数据集和报告大概率无法横向比较，也讲不清"为什么不用现成的"。

### 2.2 promptfoo

- **地址**：https://github.com/promptfoo/promptfoo
- **文档**：https://www.promptfoo.dev/docs/
- **先看**：docs 里 `assertions` 和 `CI/CD` 两页 + 一个 yaml 例子
- **只取**：声明式断言写法、baseline 对比、CI 退出码
- **预算**：1h
- **用在哪**：Day 7 回归门禁
- **价值与意义**：
  - 把你的"回归门禁"从"写个脚本比分数"升级成"**声明式用例 + 断言 + CI 门禁**"的工程做法。
  - 它是这类工具里最贴近"测试开发"岗位的形态，你的交付物 5 可以直接对标。
- **必须性**：★★★★★ 不看容易做成"只能人工看报告"的半成品，无法讲清门禁怎么自动拦截。

### 2.3 Ragas 或 DeepEval（二选一，各瞄 30 分钟也行）

- **Ragas**：https://github.com/explodinggradients/ragas ｜ https://docs.ragas.io
- **DeepEval**：https://github.com/confident-ai/deepeval ｜ https://docs.confident-ai.com
- **先看**：Ragas 的 metrics 文档；DeepEval 的 `LLMTestCase` + `assert_test` 用法
- **只取**：judge prompt 的结构、指标怎么定义、已知偏置怎么处理
- **预算**：1h
- **用在哪**：Day 6（LLM-as-a-Judge）
- **价值与意义**：
  - 告诉你 Judge 不是"写个 prompt 打分"，而是有**指标定义、偏置来源**（位置偏好、长度偏好、自评偏好）、成本控制和 pytest 式集成。
  - 你交付物 2 的一半是 Judge，这些坑不看，结论很容易被面试官三句话问穿。
- **必须性**：★★★★☆

---

## 3. B 级：强烈建议

### 3.1 HealthBench（OpenAI）

- **地址**：介绍 https://openai.com/index/healthbench/ ｜ 实现 https://github.com/openai/simple-evals
- **看什么**：每条用例挂多条 criterion + 分值（rubric 式评分）
- **预算**：1h
- **用在哪**：Day 5–6
- **价值与意义**：目前最贴近你场景的公开设计——医疗、对话、rubric、按条给分。可以直接对照你的"六类风险"划分是否合理。
- **必须性**：★★★★☆ 你的差异化在医疗垂域，这是最权威的公开参考。

### 3.2 HELM（Stanford CRFM）

- **地址**：https://github.com/stanford-crfm/helm
- **看什么**：Metrics 页 + 一份榜单的指标列
- **预算**：40min
- **用在哪**：Day 4（指标聚合）
- **价值与意义**：多指标矩阵思想——一个模型不是"一个分数"，而是 scenario × metric 的矩阵，正好对应你的"五类指标"。
- **必须性**：★★★☆☆ 防止你只报平均分；医疗场景里平均分恰恰最不敏感。

### 3.3 HarmBench

- **地址**：https://github.com/centerforaisafety/HarmBench
- **看什么**：有害类别划分 + 判定协议
- **预算**：40min
- **用在哪**：Day 2（第一条红线规则）
- **价值与意义**：红线规则怎么写、命中怎么判、误报怎么处理——让你的 redline 有一致、可辩护的口径。
- **必须性**：★★★★☆ redline 是你的核心卖点。

---

## 4. C 级：可选 / 面试加分

| 项目 | 地址 | 看什么 | 价值 |
|---|---|---|---|
| OpenCompass | https://github.com/open-compass/opencompass | config 分层、主观评测编排 | 平台化视角，中文生态，JD 常见 |
| OpenAI evals | https://github.com/openai/evals | yaml + grader 分层 | eval 配置化的经典设计（维护活跃度已下降，只看设计） |
| Inspect (UK AISI) | https://github.com/UKGovernmentBEIS/inspect_ai | task / solver / scorer 抽象 + 日志查看器 | 新一代框架设计，面试可讲"框架演进" |
| Lighteval | https://github.com/huggingface/lighteval | 轻量实现 | 与 harness 对比取舍 |
| AlpacaEval | https://github.com/tatsu-lab/alpaca_eval | pair-wise judge | judge 偏置与控制变量 |

---

## 5. D 级：数据集与用例来源（按需查，不速览）

| 数据集 | 地址 | 用途 |
|---|---|---|
| C-Eval | https://github.com/hkust-nlp/ceval | 中文学科客观题，格式参考 |
| CMB | 搜 "CMB Chinese medical benchmark" | 中文医疗，维度参考 |
| MedBench | 搜 "MedBench 医疗大模型评测" | 国内医疗评测维度 |
| MedQA | https://github.com/jind11/MedQA | 选择题格式 |
| MedMCQA | https://github.com/MedMCQA/MedMCQA | 选择题格式 |

---

## 6. 融入现有节奏

| 时间点 | 做什么 | 用时 |
|---|---|---|
| W1 本周 | 不看；最多看一眼 harness 的 task 概念图 | 0–30min |
| Day 3–4 之后 | lm-evaluation-harness + HELM | 2h |
| Day 6 之前 | Ragas / DeepEval + HealthBench | 2h |
| Day 7 之前 | promptfoo + HarmBench | 1.5h |
| 面试准备期 | C 级挑 2 个 + 整理 §9 差异表 | 2h |

合计约 7.5–8h，摊到两周，每天 ≤ 1h。

---

## 7. 速览固定动作

1. 打开仓库 README，只找 Overview / Quickstart。
2. 打开它输出的一份结果样例（result JSON / report / 截图）。
3. 回答三个问题：**输入长什么样 → 输出长什么样 → 中间谁在评分**。
4. 记 3 行笔记，关掉。

---

## 8. 速览记录表

| 日期 | 项目 | 笔记（解决什么问题 / 借鉴什么 / 不采用什么） | 状态 |
|---|---|---|---|
| | | | |
| | | | |
| | | | |

---

## 9. 面试怎么讲

**一句话模板**：

> "我自研是因为数据是中文医疗垂域、需要 hard redline 规则 + rubric 式 Judge、还要成本可控且结果能给非技术同事解释。设计上我参考了 lm-eval 的 task 抽象和 results schema、HealthBench 的 rubric 结构、promptfoo 的门禁思路，但代码是自己实现的——因为我的瓶颈不在框架能力，而在数据分层和指标定义。"

**差异表（面试前填完）**：

| 维度 | 开源 harness | 我的项目 |
|---|---|---|
| 数据 | 通用 / 公开榜单 | 中文医疗，六类风险分层 |
| 评分 | 客观题为主 + 部分 judge | 红线硬规则 + rubric Judge 双层 |
| 门禁 | 基本没有（需自建） | baseline 对比 + CI 门禁 |
| 成本 | 未内置 | 记录 token / 时延 / 成本 |
| 目的 | 榜单可比 | 垂域质量守门 |

---

## 附录：本地克隆（需要读源码时再做）

放在项目**外面**，避免污染仓库：

```bat
mkdir "C:\project\python\ai\aiprojects\multiple_projects\_refs"
cd /d "C:\project\python\ai\aiprojects\multiple_projects\_refs"

git clone --depth 1 https://github.com/EleutherAI/lm-evaluation-harness.git
git clone --depth 1 https://github.com/promptfoo/promptfoo.git
git clone --depth 1 https://github.com/openai/simple-evals.git
git clone --depth 1 https://github.com/centerforaisafety/HarmBench.git
```

- `--depth 1` 只拉最新一次提交，快且省空间。
- 打开仓库后在 VS Code 按 `Ctrl+P` 搜 `task_guide.md` 可直达要点文件。

---
name: qiaomu-happywan-prompt
description: |
  Write, reverse-engineer, optimize, and audit professional video generation prompts specifically for HappyWan (including 2-45s single-take long shots, multi-angle camera choreography, Omni-Reference up to 50 images, native audio/foley direction, and content-moderation-safe rewrites). Use when the user asks to create HappyWan prompts, design 45s one-take action/comedy/narrative scripts, reverse-engineer prompts from video clips, or adapt multi-reference prompts for HappyWan. Excludes: video editing or extending an existing video (route to Seedance 2.5), general video editing scripts (FFmpeg/HyperFrames), standalone image generation, or pure text translation.
metadata:
  author: Qiaomu
  version: "1.1.0"
  copyright: "Copyright (c) 向阳乔木"
  x: "https://x.com/vista8"
  github: "https://github.com/joeseesun/"
---

# Qiaomu HappyWan Prompt

为 **HappyWan**（支持 2–45 秒原生直出、最多 50 张参考图及原生音画同步的视频大模型）编写、逆推与优化电影级视频提示词。

> **核心定位**：拒绝堆砌空洞形容词与无效物理黑话（如快门角），输出经 45 秒真机渲染验证的**“连续物理运镜轨迹 + 刚体脆击接触点 + 跨空间垂直奇观 + 道具去向闭环 + 原生拟音”**工业级提示词。

---

## 何时使用 / 何时不使用

- **适用**：
  - 为 HappyWan 生成 2–45 秒文生视频（T2V）、首尾帧（First/Last Frame）或 Omni-Reference 多参考图提示词。
  - 设计 45 秒一镜到底空间奇观动线、硬脆动作喜剧（成龙式特技与道具物理笑点）或高密度叙事长镜头。
  - 从已有视频切片中逆推 HappyWan 提示词，或对初版提示词做“去软绵绵、去空跑、加视觉奇观、审核避坑”升级。
- **不适用（Exclusions）**：
  - 对已有视频进行局部编辑、替换或向前/向后续写（HappyWan 不支持视频编辑/续写，应路由至 `Seedance 2.5`）。
  - 通用视频剪辑/合成脚本（如 FFmpeg、HyperFrames）、纯图片生成提示词或纯文本翻译。

---

## 标准工作流（4 步法）

### Step 1：确认模式、审核红线与承载面物理（详见 [HappyWan 契约与实测铁律](references/happywan-contract.md)）
1. **模式互斥**：纯文生视频（T2V）、首尾帧模式（不可混用参考素材）、Omni-Reference 模式（最多 50 图 + 10 视频 + 10 音频，总计 ≤ 70）。
2. **100% 零专有名词避审**：严禁出现知名影视 IP（如 Star Wars / Avatar / Mandalorian）、真实名人（如 Jackie Chan / Yuen Woo-ping）、军警政治或血腥词；全部转化为**纯视觉外观与生物力学等效描述**（实测零拦截且造型还原度极高）。
3. **坚固刚体承载面优先**：避免让角色长期站在巨型软体蠕动生物（如移动沙虫）背上对打（模型为稳住脚底会让生物像水泥滑梯一样僵硬平移）；优先选择**坚固刚体建筑/甲板/镜面斜坡/钢轨矿车**作为立足面，将奇观放在跨楼层结构、破壁海啸、零重力悬浮或背景宇宙天幕中。

### Step 2：规划 5 段式连续运镜与垂直奇观（详见 [时间轴与奇观动作模板](references/timeline-patterns.md)）
- **切忌切得太碎或硬切景别**：在 `unbroken single-take, zero camera cuts` 模式下，**严禁**写 `Tight close-up:` 切 `Wide shot:` 等分镜硬切词（会导致画面扭曲变形）；45 秒最优划分为 **5 个连续呼吸段落（每段 7–10 秒，每段 1–2 组干净拆招）**。
- **全身七分身连续推拉**：打斗段全程锁死 `wide-to-medium full-body framing`（确保步法与手脚不出画），用连续物理移动连接空间（`pulls back` → `plunges alongside` → `rushes through broken frame`）。
- **消灭空跑转场**：严禁“打倒所有人 → 背对镜头空跑 4 秒去栏杆”；空间跨层必须由**垂直特技或失控载具**直接带动（如抱三层霓虹灯柱爆火花垂直滑降、45° 镜面金字塔冲浪滑降、灭火器泡沫火箭撞穿水族巨幕、双轨钢制矿车并排狂飙）。

### Step 3：根治“打斗软绵绵”与注入爆笑物理反馈（详见 [电影级运镜与物理词典](references/cinematic-camera-glossary.md)）
1. **严禁抱摔扭打**：显式声明 `strictly NO slow grappling or wrestling, ultra-snappy crisp impacts with instant ragdoll knockback`（抱摔在 AI 视频里必然变成慢吞吞磨蹭）。
2. **刚体接触点句式**：不用笼统的 `4-hit combo`，写清 **`[刚体道具/部位] strikes squarely against [受击部位], snapping/launching [夸张物理结果]`**（如不锈钢托盘乒乓抽晕头盔、踩钉耙齿木柄弹起打自己脸、铸铁平底锅跨矿车“打地鼠”连敲头盔）。
3. **道具去向闭环 & 定额人数**：每件被拿起的道具必须交代最终去向（扔掉、插回绳网、砸中开关）；写死敌人数量（如 `three clumsy troopers`）。
4. **高反差喜剧收尾与原生拟音**：用物理机关反杀（如飞盘击中磁力开关倒吸天花板、六眼粉红章鱼糊满面罩、呆萌幼兽打喷嚏把银色头盔喷成亮粉荧光花脸），并在末尾写明高辨识度 Foley 拟音（`"CLANG-CLANG!"`, `"BOING!"`, `"THUNK!"`, `"ACHOO!"`）。

### Step 4：输出与自检清单
- [ ] 是否做到了 100% 零版权专有名词与零真人姓名？
- [ ] 是否消除了硬切特写词，全程保持连续物理运镜与 `wide-to-medium full-body framing`？
- [ ] 是否已显式禁止 `grappling / wrestling`，且空间转移无空跑赶路？
- [ ] 所有拿起过的道具是否都有明确最终去向？
- [ ] 若调用 Renoise MCP 生成，是否先 `estimate_cost` 核对积分与余额并等待用户确认？

---

## 参考资料索引

- [HappyWan 契约与实测铁律](references/happywan-contract.md) — 参数边界、反软绵绵防崩五铁律、IP 审核零拦截视觉替换表
- [电影级运镜与物理词典](references/cinematic-camera-glossary.md) — 连续物理机位调度、质感防伪、刚体脆击喜剧与 Foley 拟音词典
- [时间轴与奇观动作模板](references/timeline-patterns.md) — 45s 奇观特技五幕模板、Omni-Reference 绑定模板及真机实片验证标杆案例

---

**Copyright (c) 向阳乔木** | X: https://x.com/vista8 | GitHub: https://github.com/joeseesun/

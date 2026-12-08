---
name: qiaomu-happywan-prompt
description: |
  Write, reverse-engineer, optimize, and audit professional video generation prompts specifically for HappyWan (including 2-45s single-take long shots, multi-angle camera choreography, Omni-Reference up to 50 images, native audio/foley direction, and content-moderation-safe rewrites). Use when the user asks to create HappyWan prompts, design 45s one-take action/comedy/narrative scripts, reverse-engineer prompts from video clips, or adapt multi-reference prompts for HappyWan. Excludes: video editing or extending an existing video (route to Seedance 2.5), general video editing scripts (FFmpeg/HyperFrames), standalone image generation, or pure text translation.
metadata:
  author: Qiaomu
  version: "1.0.0"
  copyright: "Copyright (c) 向阳乔木"
  x: "https://x.com/vista8"
  github: "https://github.com/joeseesun/"
---

# Qiaomu HappyWan Prompt

为 **HappyWan**（支持 2–45 秒原生直出、最多 50 张参考图及原生音画同步的视频大模型）编写、逆推与优化电影级视频提示词。

> **核心定位**：不堆砌空洞的画质形容词，而是输出**“导演简报（Director's Brief）+ 非重叠秒级时间轴 + 道具物理去向闭环 + 原生拟音”**的工业级提示词。

---

## 何时使用 / 何时不使用

- **适用**：
  - 为 HappyWan 生成 2–45 秒文生视频（T2V）、首尾帧（First/Last Frame）或 Omni-Reference 多参考图提示词。
  - 设计长镜头空间动线（一镜到底）、分时段动态运镜、成龙式动作喜剧或强物理交互场景。
  - 从已有视频切片中逆推 HappyWan 提示词，或对初版提示词做“运镜升级 + 道具防消失 + 审核避坑”优化。
- **不适用（Exclusions）**：
  - 对已有视频进行局部编辑、替换或向前/向后续写（HappyWan 不支持视频编辑/续写，应路由至 `Seedance 2.5`）。
  - 通用视频剪辑/合成脚本（如 FFmpeg、HyperFrames）、纯图片生成提示词或纯文本翻译。

---

## 标准工作流（4 步法）

### Step 1：确认模式与硬约束
先核对生成模式与物理边界，详见 [HappyWan 契约与审核避坑](references/happywan-contract.md)：
1. **模式互斥**：纯文生视频（T2V）、首尾帧模式（不可混用参考素材）、Omni-Reference 模式（最多 50 图 + 10 视频 + 10 音频，总计 ≤ 70）。
2. **时长与规格**：整数 `2–45s`；`480p / 720p / 1080p`；比例 `16:9 / 9:16 / 1:1 / 4:3 / 3:4 / 21:9`（首尾帧模式省略比例）；提示词 ≤ 20,000 字符。
3. **IP 与审核扫描**：若包含知名 IP（如星球大战、漫威）、真实名人、军警政治或血腥画面，**主动提供两版**——原意版 + 无版权纯视觉等效替换版，防止提交被拒。

### Step 2：选择结构模板与空间动线
根据时长选择对应结构，详见 [时间轴与动作模板库](references/timeline-patterns.md)：
- **16–45 秒一镜到底**：采用**五幕空间动线法**（`0–5s 静极思动破冰` → `5–15s 地面环绕交互` → `15–24s 垂直升维转移` → `24–34s 破壁物理转场` → `34–45s 散落物混战与高光定格`）。
- **2–15 秒单镜头**：采用**非空开场帧 + 单一主运镜 + 明确结束状态**。
- **多参考图绑定**：使用 `@material:<id>` 或 `图1 / 视频1 / 音频1` 显式指代每个资产的职责，禁止冲突描述。

### Step 3：注入运镜、物理闭环与原生音频
用专业电影语言替换笼统描述，详见 [电影级运镜与物理词典](references/cinematic-camera-glossary.md)：
1. **分时段独立运镜**：每个时间段绑定明确机位变化（如 `Extreme Close-Up → Pull-Back`、`Low-Angle 360° Orbital`、`Whip-Pan`、`Over-the-Shoulder Dive`），避免全片只有一句泛泛的跟拍。
2. **道具去向闭环**：凡被角色拿取、投掷、破坏的道具（平底锅、梯子、茶碗、瓜果等），必须交代其**最终去向**（砸中谁、扔在地上、散落何处），否则长镜头中易凭空消失。
3. **控制同屏人数**：明确写出固定人数（如 `three troopers`），防止模型在长镜头中不断刷出多余角色。
4. **原生音画同步**：用双引号 `""` 写简短台词，用具体拟音词（Foley，如 `"CLANG!"`, `shattering glass`, `buzzing stun baton`）强化物理打击感与节拍。

### Step 4：输出与自检清单
向用户交付提示词时，默认提供**英文主 Prompt**（物理与运镜响应最精准）+ **中文结构化说明**，并在输出前自检：
- [ ] 时间轴是否连续且无重叠？每段末尾是否有清晰的“结束状态”？
- [ ] 是否包含“零塑料 CGI 感”等质感锚点与明确负面约束？
- [ ] 所有被拿起的道具是否都有交代去向？
- [ ] 若调用 Renoise MCP 生成，是否先用 `estimate_cost` 核对积分与余额并等待用户确认？

---

## 参考资料索引

- [HappyWan 契约与审核避坑](references/happywan-contract.md) — 参数边界、模式互斥、道具闭环铁律、IP 审核安全替换表
- [电影级运镜与物理词典](references/cinematic-camera-glossary.md) — 融合开源社区精华的镜头语言、焦段、光影与物理动作词库
- [时间轴与动作模板库](references/timeline-patterns.md) — 45s 五幕一镜到底、成龙式喜剧动作配方、Omni-Reference 绑定模板与标杆案例

---

**Copyright (c) 向阳乔木** | X: https://x.com/vista8 | GitHub: https://github.com/joeseesun/

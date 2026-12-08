# HappyWan 参数契约与审核避坑指南

> 编写或审查任何 HappyWan 提示词前，必须先核对以下硬约束。

---

## 1. 模型硬参数边界

| 维度 | 允许范围 / 约束 | 说明与最佳实践 |
|---|---|---|
| **时长（duration）** | 整数 `2–45` 秒（默认 5s） | 15s 以上长镜头必须采用分秒时间轴写法 |
| **分辨率（resolution）** | `480p` / `720p` / `1080p` | 试跑验证动作与运镜优先 `480p`；成片直出用 `720p` 或 `1080p` |
| **画幅（ratio）** | `16:9` / `9:16` / `1:1` / `4:3` / `3:4` / `21:9` / `adaptive` | 首尾帧模式必须**省略** `ratio` |
| **提示词长度** | 最高 `20,000` Unicode 字符 | 45 秒精细分镜建议控制在 1,500–3,500 字符，信息密度最高 |
| **原生音频** | 默认开启（`audioGeneration: true`） | 显式描述环境音、物理拟音（Foley）与简短台词可大幅提升打击节奏 |
| **参考素材上限** | 最多 `50` 图、`10` 视频、`10` 音频（总数 ≤ 70） | 参考视频/音频总长各 ≤ 45s，单段 ≥ 1s |

---

## 2. 模式互斥与能力边界

1. **首尾帧模式 ≠ 参考模式**：设置 `first_frame` / `last_frame` 时，**严禁**同时传入 `reference_image` / `reference_video` / `reference_audio`。
2. **不支持视频编辑与续写**：HappyWan 不能对已有视频做局部修改、物体移除/替换或向前向后延长；遇到此类需求，必须转交 `Seedance 2.5`。
3. **参考素材标签规则**：
   - 在 Renoise 等平台调用时，提示词中写入 `@material:<id>`（系统会自动转写为 `图1` / `视频1` / `音频1`）。
   - 多图参考时，**禁止不同参考图在服装、道具数量或位置上相互冲突**——如果图1和图2对同一把剑描述不一致，模型会把两把剑都画出来。

---

## 3. 长镜头防崩三铁律

1. **道具去向闭环（Prop Lifecycle）**：
   - HappyWan 的核心规律：**没有交代最终去向的道具容易在几秒后凭空消失**。
   - 错误：`He grabs a frying pan and blocks the baton.`
   - 正确：`He snatches a frying pan, blocks the baton with a loud clang, hurls the pan like a frisbee knocking the second guard over a booth, and the pan clatters onto the floor.`
2. **明确同屏角色数量（Fixed Cast Count）**：
   - 避免写 `a group of enemies` 或 `a squad`，模型会在 45 秒内不断刷出新路人/新杂兵。
   - 必须写死数量，如：`exactly three clumsy troopers inside the diner, and two reinforcements outside`。
3. **非空开场帧（Non-Empty Opening Frame）**：
   - 0–1 秒不能只写“镜头慢慢推近一个空房间”，必须写清人物**正在进行的动作**（如正在端碗喝茶、正在夹面条）。

---

## 4. 严格内容审核与无版权等效替换表

HappyWan 的内容审核非常严格，**禁止**以下元素直接出现：
- 血腥暴力（gore / blood splatter）
- 政治、真实军警（politics / military / police）
- 真人明星姓名（real celebrities）
- 知名版权 IP 专有名词（well-known IP）

若用户需要知名 IP 风格的动作短片，准备**无版权纯视觉等效替换词**备用：

| 敏感 / IP 原词 | 无版权等效视觉描述（Safe Equivalent） |
|---|---|
| `Mandalorian / Beskar armor` | `weathered silver sci-fi bounty hunter in full metallic T-visored helmet and tattered cape` |
| `Imperial Stormtroopers` | `clumsy white-armored galactic shock troopers in glossy white full-face helmets` |
| `Lightsaber` | `glowing plasma energy blade` |
| `Blaster / Gun` | `sci-fi energy carbine / stun baton`（优先用冷兵器或日常杂物代替枪械） |
| `Jackie Chan`（作为人名） | `classic Hong Kong slapstick kung fu prop-fighting choreography`（用风格词代替真人名） |
| `Blood / Gore` | `sparks, dust clouds, shattered props, comic knockouts`（用火花、烟尘、碎屑与喜剧击晕代替血腥） |

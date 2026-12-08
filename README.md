# Qiaomu HappyWan Prompt

专门针对 **HappyWan**（2–45 秒原生直出、最多 50 张参考图、原生音画同步）的电影级视频提示词工程 Skill。

> **核心理念**：不堆砌空洞画质词，而是用 **「导演简报 + 非重叠秒级时间轴 + 分时段运镜切换 + 道具物理去向闭环 + 原生拟音」**，让 45 秒一镜到底动作戏稳而不崩。

---

## 核心能力

1. **45 秒一镜到底「五幕空间动线」编排**：从静态破冰到地面环绕、垂直升维、破壁转场、散落物收尾，用物理破坏替代剪辑。
2. **电影级分时段运镜注入**：融合开源视频提示词库（`AI-Cinematic-Prompt-Director`、`ZeroLu/awesome-seedance`、`ofoxai/awesome-ai-video-prompts` 等）的专业镜头语言，避免全程单一跟拍。
3. **道具去向闭环与定额角色防崩**：解决长镜头中道具凭空消失、背景不断刷出多余路人的痛点。
4. **Omni-Reference 多图绑定与审核避坑**：规范 `@material:<id>` / `图1` 绑定，并为知名 IP / 敏感元素提供无版权纯视觉等效替换。

---

## Prerequisites / 前置条件

- [ ] 已安装支持 Agent Skills 的客户端（Claude Code / Codex / Antigravity / OpenClaw 等）。
- [ ] 可访问 HappyWan 平台或已配置支持 HappyWan 的生成接口（如 Renoise MCP）。
- [ ] 若需运行本地校验与触发测试，需具备 `python3` 环境。

---

## 安装与使用

### 安装

```bash
npx skills add joeseesun/qiaomu-happywan-prompt
```

或本地直接使用 `~/.agents/skills/qiaomu-happywan-prompt`。

### 你可以直接这样说（Natural-language examples）

直接对你的 AI Agent 用自然语言提问即可触发：

- “帮我写一个 HappyWan 45 秒一镜到底的武侠打斗喜剧提示词”
- “分析这段视频切片，逆推出 HappyWan 提示词”
- “优化我这个 HappyWan 提示词，让运镜和打斗节奏更紧凑”
- “我要用 HappyWan 挂多张参考图做连续招式打斗，提示词怎么写”
- “Optimize this HappyWan prompt for 45s one-take camera choreography and moderation-safe equivalents”

---

## 本地校验与评估命令

```bash
python3 ~/.agents/skills/qiaomu-meta-skill/scripts/validate_skill.py .
python3 ~/.agents/skills/qiaomu-meta-skill/scripts/export_skill_ir.py . --output reports/skill-ir.json
python3 ~/.agents/skills/qiaomu-meta-skill/scripts/trigger_eval.py . --cases evals/trigger_cases.json --output reports/trigger-eval.json
```

---

## 常见问题排查（Troubleshooting）

- **道具在长镜头中途消失**：检查提示词中是否为每个被拿取的道具写了“最终去向”（如“扔在地上”“砸中对手”）。
- **提交后触发内容审核拦截**：使用 `references/happywan-contract.md` 中的无版权等效替换表，将知名 IP/军警/真人名替换为纯视觉外观描述。
- **需要编辑或延长已有视频**：HappyWan 不支持视频编辑与续写，请改用 `Seedance 2.5`。

---

## 目录结构

```text
qiaomu-happywan-prompt/
├── SKILL.md                             # 路由入口与 4 步工作流
├── README.md                            # 说明文档
├── manifest.json                        # 包元数据与成熟度声明
├── agents/interface.yaml                # 跨平台接口定义
├── evals/trigger_cases.json             # 触发边界测试集
├── references/
│   ├── happywan-contract.md             # HappyWan 参数契约、道具闭环与审核替换表
│   ├── cinematic-camera-glossary.md     # 电影级运镜、光学、物理动作与拟音词典
│   └── timeline-patterns.md             # 45s 五幕一镜到底、喜剧动作与多图参考模板
└── reports/
    └── prior-art-research.md            # 开源视频提示词库调研与综合报告
```

---

<!-- qiaomu-profile:start -->
## 关于向阳乔木

向阳乔木（乔向阳 / Joe）是一位实践型 AI 产品与内容创作者，长期把前沿 AI 变化转译成可复用的工作流、产品判断、AI 编程实践、AI 搜索实践和 GEO/AI 营销方法。

- 个人网站: https://qiaomu.ai
- 博客: https://blog.qiaomu.ai
- X: https://x.com/vista8
- GitHub: https://github.com/joeseesun/
- 微信公众号: 向阳乔木推荐看

### 支持与关注

| 打赏支持 | 微信公众号 |
|---|---|
| <img src="assets/qiaomu-profile/qiaomu_reward_qr.png" alt="向阳乔木打赏二维码" width="180" /> | <img src="assets/qiaomu-profile/qiaomu_wechat_public_account_qr.jpg" alt="向阳乔木推荐看公众号二维码" width="180" /> |
| 感谢支持乔木持续分享 AI 实践 | 扫码关注「向阳乔木推荐看」 |

<!-- qiaomu-profile:end -->

## License

MIT License — **Copyright (c) 向阳乔木** | X: https://x.com/vista8 | GitHub: https://github.com/joeseesun/

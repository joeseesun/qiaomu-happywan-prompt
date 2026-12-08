# 电影级运镜与物理动态词典

> 综合 `AI-Cinematic-Prompt-Director`、`ZeroLu/awesome-seedance`、`ofoxai/awesome-ai-video-prompts`、`ai-boost/awesome-image-video-prompts` 与 `YouMind-OpenLab/awesome-seedance-2-prompts` 等开源提示词库提炼的高效词汇。

---

## 1. 运镜与机位调度（Camera Mechanics）

避免整段只写 `tracking shot`，应按时间轴分段切换机位：

- **开场揭示类**：
  - `Extreme close-up (ECU) to rapid pull-back reveal`（极近景特写急速拉远揭露全景）
  - `Low-angle upward tilt`（低角度仰拍上摇）
  - `Overhead bird's-eye top-down`（垂直俯拍建立空间）
- **贴身动作跟拍类**：
  - `Low-angle 360° high-speed orbital tracking`（低角度 360° 高速环绕跟拍）
  - `Whip-pan upward`（甩镜急速上摇追随腾空动作）
  - `Tight over-the-shoulder (OTS) dive`（紧贴过肩俯冲跟拍）
  - `Steadicam lateral tracking pan`（斯坦尼康高速横向滑轨跟拍）
  - `FPV drone sweep`（穿越机式高速俯冲穿梭）
- **节奏收尾类**：
  - `Snap into crisp medium close-up`（干脆切入/推至清晰中近景）
  - `Rack focus from foreground debris to subject`（焦点从前景碎屑拉至主体）
  - `Controlled kinetic bob, zero erratic drift`（克制的手持呼吸感，无失控漂移）

---

## 2. 光学与画质质感锚点（Lens & Texture）

- **镜头与景深**：`35mm anamorphic lens`, `50mm portrait focal length`, `shallow depth of field`, `natural bokeh`, `subtle anamorphic lens flare`, `24fps cinema motion blur`
- **质感防伪（杜绝 AI 塑料感）**：`gritty live-action realism`, `weathered metal scratches`, `natural fabric weight and physics`, `zero plastic CGI look`, `no digital smoothing`
- **光影氛围**：`volumetric god rays piercing through dust`, `dramatic chiaroscuro contrast`, `moody neon rim light`, `golden hour backlighting`, `warm tungsten interior vs harsh sunlit exterior`

---

## 3. 动作物理与打击反馈（Physics & Choreography）

让打斗不“飘”、不“滑步”的关键动词与状态词：

- **打击停顿与能量释放**：`sharp impact hit-stop`, `bright sparks shower the lens`, `shockwave of dust`, `splintering wood and shattering ceramic debris`
- **成龙式喜剧动作词汇**：
  - `slapstick prop-fu choreography`（杂物功夫喜剧编排）
  - `spinning like a human helicopter`（原地螺旋旋转）
  - `bonks helmets together like cymbals`（像敲铙钹一样撞击头盔）
  - `comical domino pile-up`（多米诺骨牌式连环滑倒）
  - `dangles upside down kicking legs in panic`（倒挂乱蹬腿）
  - `shakes out sore knuckles in a wince`（疼得甩手腕/指关节微表情）

---

## 4. 原生拟音词表（Foley & Audio Cues）

将拟音写进提示词末尾或动作句中，可显著增强画面的物理同步感：

- **金属与武器**：`sharp metallic "CLANG!"`, `swords clashing with ringing steel`, `buzzing electric stun baton`
- **破坏与环境**：`exploding glass shards`, `crashing wooden table`, `hundreds of melons thudding on cobblestones`, `sizzling diner grill`
- **喜剧人声与配乐**：`muffled grunts inside helmets`, `terrified crowd gasps`, `upbeat percussive kung-fu action drums`, `no background music`（需要纯环境音时显式声明）

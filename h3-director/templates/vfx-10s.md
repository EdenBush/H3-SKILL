# 术法 / 奇观场 10 秒骨架

**使用说明**：用于开大、召唤、变身、巨物降临、大型封印/解封、元素爆发、仪式施法。**文戏用 `scene-10s.md`；纯打斗/近身交锋用 `fight-10s.md`；这一份只管"一个物理事件从取能到释放"的奇观场。** 有术法对轰的打斗，配合 `fight-10s.md` 的交锋账本与 `execution-audit.md` 的对轰交点使用；要"痛感/同拍双动/六帧重击/对轰僵持"时，再加 `pain-fight.md` 与 `fight-pain-10s.md`。

默认 **6 镜**，可 5–7 镜。六镜不是配额，是六个职务；职务不能丢（`vfx-design.md` 6.1）。**先读 `vfx-design.md` 2.1–2.3 与第六节，再套本骨架。**

**动笔前先锁六件：**

1. 视觉档位与风格锁（`visual-tiers.md`）
2. 镜数与角度档位（`camera.md` 零）
3. 地标句 / 环境句（剧集必填，单条可简写）
4. **事件主轴**（一句话因果链）
5. **能量账本**（源/路/蓄/轴/反/留）
6. **是否用冲击帧**（用则读 `impact-frame.md`，并确认风格允许）

---

## 一、六镜表（先填这张，再写正文）

| # | 职务 | 默认时间 | 机位 | 主视觉任务 | 这一镜必须发生 | 切因 |
|---|---|---|---|---|---|---|
| 1 | **起念** | 0.0–1.1s | 眼部 ECU 或低机位全身 | 建立意图 | 眼神/手印/源点亮；环境第一反应 | 从"无事"到"她要做" |
| 2 | **起势** | 1.1–2.5s | 3/4 低机位中近景 | 打开源 | 源开启；能量路径第一段点亮；轻物启动 | 从"意图"到"能量上路" |
| 3 | **成域** | 2.5–4.1s | 正面低机位中景 | 看懂主形 | 主形轮廓/体积/可数结构；尺度参照 | 从"能量"到"形态" |
| 4 | **奇观** | 4.1–5.7s | 斜前方近景/中景 | 记住这个效果 | 内外对照；材料细节；一个视觉奇观 | 从"形态"到"奇观" |
| 5 | **宣令** | 5.7–7.5s | 面部近景，静止，锁焦 | 触发临界 | 一句台词；能量峰值；触发动作；台词后 VFX 反应 | 从"蓄"到"发" |
| 6 | **释放** | 7.5–10.0s | 正面低机位/广角 | 看懂后果 | 单轴释放；反作用；环境阶梯；残留；视觉落点 | 从"发"到"留下什么" |

**五镜版**：合并 3+4，但那一镜必须同时说清结构与奇观。
**七镜版**：拆 6 为"释放 + 余波"，余波镜给残留与收束。
**四镜版不是术法场**：回到 `scene-playbooks.md` 的动作五段，或拆成两个单元；`scene-10s.md` 骨架 G 是叙事场，不是四镜动作场。

---

## 二、七段骨架

```text
{{SLOT_DECL}}

CHARACTER: {{STYLE_LOCK}}. {{WORLD_OR_LANDMARKS}}. {{CASTER_IDENTITY}}. {{TARGET_OR_GIANT_IDENTITY}}. {{GIANT_SCALE_REFERENCE}}.

POSE AND STAGING: {{CASTER_POSITION_AND_STANCE}}. {{SOURCE_POSITION_RELATIVE_TO_BODY}}. {{TARGET_POSITION_AND_DISTANCE}}. {{FOREGROUND_LAYERS}}.

TIMELINE:
Event spine: {{SOURCE}} → {{PATH}} → {{FORM}} → {{CRITICAL}} → {{COMMAND}} → {{AXIS}} → {{REACTION}} → {{RESIDUAL}}.
Energy ledger: source {{...}}; path {{...}}; charge {{...}}; axis {{...}}; reaction {{...}}; residual {{...}}.

0.00-1.10s: [Shot 1 | {{EYE_ECU_OR_LOW_FULL}}] {{CASTER_INTENT}}, {{FIRST_ENERGY_SIGN}}, {{ENVIRONMENT_FIRST_RESPONSE}}. Camera: {{HEIGHT}} at {{ANGLE}}, {{LENS}}, {{SHOT_SIZE}}, {{FOREGROUND}}; Push In, small amplitude, fast speed.
1.10-2.50s: At 00:01.100, the camera cuts to [Shot 2 | {{THREE_QUARTER_LOW_MEDIUM}}] {{SOURCE_OPENS}}, {{ENERGY_PATH_BEGINS}}, {{LIGHT_AND_AIR_RESPONSE}}. Camera: Arc Shot, small amplitude, fast speed.
2.50-4.10s: At 00:02.500, the camera cuts to [Shot 3 | {{FRONTAL_LOW_MEDIUM}}] {{MAIN_FORM_FORMS}}, {{STRUCTURE_COUNT}}, {{SCALE_REFERENCE}}. Camera: Push In, small amplitude, fast speed.
4.10-5.70s: At 00:04.100, the camera cuts to [Shot 4 | {{OBLIQUE_CLOSE}}] {{WONDER_SHOT}}, {{INNER_OUTER_CONTRAST}}, {{MATERIAL_DETAIL}}. Camera: Truck {{LEFT_OR_RIGHT}}, small amplitude, slow speed.
5.70-7.50s: At 00:05.700, the camera cuts to [Shot 5 | {{FACE_CLOSE_STATIC}}] {{COMMAND_LINE}}, {{ENERGY_PEAK}}, {{TRIGGER_ACTION}}. Camera: Static, focus locked on her face.
7.50-10.00s: At 00:07.500, the camera cuts to [Shot 6 | {{FRONTAL_LOW_WIDE}}] {{RELEASE_AXIS}}, {{REACTION_FORCE}}, {{ENVIRONMENT_LADDER}}, {{RESIDUAL_AND_LANDING}}. Camera: Pull Out, large amplitude, fast speed, impact shake, settle by {{SETTLE_TIME}}.

CAMERA: {{GLOBAL_CAMERA_POLICY}}. {{SHOT_6_GEOMETRY}}. {{IMPACT_FRAME_CAMERA_NOTE}}.

PHYSIOLOGY PRIORITY: {{CASTER_MICRO_BEATS}} > {{BREATH}} > {{EYES}} > {{HAND_TENSION}} > {{STANCE_SHIFT}} > {{AFTERMATH_BREATH}}.

LIGHT AND ATMOSPHERE: {{KEY_LIGHT_POSITION_AND_COLOR}}, {{ENERGY_LIGHT_ON_CASTER_AND_ENVIRONMENT}}, {{EXPOSURE_RULE}}.

CONSISTENCY LOCK: {{HEADCOUNT}}; {{CASTER_IDENTITY}}; {{FORM_INVARIANTS}}; {{ENERGY_ORDER_LOCK}}; {{SINGLE_AXIS_LOCK}}; {{IMPACT_FRAME_LOCK}}; {{RESIDUAL_STATE}}.

overall_soundscape: {{SOUND_LADDER}}, {{PEAK_SYNC}}, {{SILENCE_ACCENT}}, {{DISTANCE_DELAY}}.

non_diegetic_music: {{MUSIC_OR_N/A}}
```

**用冲击帧时**：把上面 7.50–10.00s 这一条**替换成三段**——释放 → 冲击帧（0.15–0.2s）→ 后果（见第四节）。`{{CONTACT_START}}` / `{{CONTACT_END}}` 填冲击帧的起止，时间码首尾相接。
**不用冲击帧时**：保持 7.50–10.00s 这一条，不要插入任何冲击帧时间码。

---

## 三、事件主轴与能量账本：填法

**事件主轴**不是分镜，是一口气能读完的因果链：

```text
谁 → 从什么源取能 → 沿什么路径传导 → 形成什么主形 → 在哪一刻临界
→ 谁触发 → 沿哪条轴释放 → 施法者与环境承受什么 → 留下什么
```

**填好的例子（书页封印）：**

```text
Event spine: The floating seal wakes behind her → pages pour from the open book → a dense sphere of individual sheets forms around her → the sphere compresses to a white core → she speaks the command → the front shell bursts along one forward axis into the lens → the rear shell remains and holds her silhouette → the pages scatter and fall.
Energy ledger: source = the floating seal behind her; path = seal → book → pages → sphere → front shell; charge = slow rotation → acceleration → white core; axis = one forward axis toward the lens; reaction = her hair and sleeves are blown back and her stance sinks; residual = the rear shell, drifting pages, a fading seal.
```

**填好的例子（机甲合炮）：**

```text
Event spine: Six wing pairs unfold from the back → the chest core spins up and draws energy → the right arm blade rotates ninety degrees into a gun mount while the left cannon extends → the two arms lock at the chest into one long railgun → the core feeds the barrel → the shot fires along one line through the clouds into the far hills → the mech slides back half a step and its feet plow trenches → after the shot, the whole body folds into a tank.
Energy ledger: source = the chest core; path = core → spine conduits → both inner-arm conduits → gun breech; charge = ring rotation → white-hot core → barrel light fills from breech to muzzle; axis = one line from the muzzle through the clouds into the hills; reaction = the mech slides back, the feet plow sand, the wings flatten as bracing; residual = the burning crater, the cloud hole, the tank form.
```

**中文版同一件事**（中文稿也保留 `Event spine:` / `Energy ledger:` 两个标记，方便脚本与人工核对）：

```text
Event spine: 身后的圣印苏醒 → 书页从圣典连续飞出 → 在她周围结成致密纸球 → 纸球压缩至白金核心 → 她说出封印令 → 前侧球壳沿单一前向轴解构冲镜 → 后侧纸层保留、映出她的剪影 → 书页散落、余风回卷。
Energy ledger: 源=身后悬浮圣印；路=圣印→圣典→书页→纸球→前侧壳；蓄=慢转→加速→白金核心；轴=一条前向轴、朝镜头；反=发丝与宽袖后拉、重心下沉；留=后侧壳、飘落书页、渐暗圣印。
```

**六项缺一不可：**

| 项 | 写不出来时问 |
|---|---|
| 源 | 这股能量到底从哪来？ |
| 路 | 它经过身体的哪些部件？先亮哪里、后亮哪里？ |
| 蓄 | 每一阶段观众看到什么变化？临界点长什么样？ |
| 轴 | 最后沿哪条线出去？朝镜头还是背镜头？ |
| 反 | 施法者/武器/地面怎么承受？ |
| 留 | 结束后地上、空中、身上还剩什么？ |

---

## 四、冲击帧插入（可选）

只在**最大的一次接触顶点**用一次。**用的时候，把第 6 镜的 7.50–10.00s 这一条替换成下面三段**；不用就保持原一条。它不单独占 `[Shot N]`。

```text
7.50-{{CONTACT_TIME_START}}s: [Shot 6 | {{FRONTAL_LOW_WIDE}}] The release travels toward the contact along {{AXIS}}; {{REACTION_FORCE}}; the camera pulls out, large amplitude, fast speed.
{{CONTACT_TIME_START}}-{{CONTACT_TIME_END}}s: [Impact frame — 0.15s, static, zero motion within the frame] At the instant {{ATTACKER_OR_ENERGY}} contacts {{TARGET_AT_CONTACT_POINT}}, the image cuts to a flat graphic impact frame: a white-hot core at the contact point, jagged red-black radial bursts, ink splatter, chromatic separation, a canted graphic composition, and two coarse black silhouettes — {{ATTACKER_SILHOUETTE}} on the left, {{TARGET_SILHOUETTE}} at the centre — both clearly readable, with the effects sitting behind and around the silhouettes. The frame holds completely still for 0.15s, then cuts back to the realistic render.
{{CONTACT_TIME_END}}-10.00s: Back in the realistic render, at the same contact point, {{CONSEQUENCE_BEGINS}}; {{ATTACKER}} continues along the same direction, {{REACTION_FORCE}}; the camera settles by {{SETTLE_TIME}}.
```

**三段必须首尾相接**；不要在原 7.50–10.00s 之外另起一条冲击帧时间码，否则会重叠，`check_prompt.mjs` 会判失败。

**用之前确认：** 风格允许断裂（3DCG/三渲二/漫剧/自定义动画）；真人档默认不用；一个单元最多一次；剪影姿态与接触帧一致；后果在写实里发生。详见 `impact-frame.md`。

---

## 五、机位政策（写在 CAMERA 段或第一镜前）

```text
Camera policy: low-angle coverage is the default; the command shot sits at eye level; the release shot drops to a low frontal angle. Wide lenses are reserved for the giant form and the release; a longer lens carries the eye and the command. Medium and close shots dominate; a full wide appears only for one brief scale reveal. At least three shots carry a foreground layer of pages, water, dust or debris. Each shot has one primary move; only the release shot uses a large pull-out with impact shake, and it settles by {{SETTLE_TIME}}.
```

这段政策让六镜共享同一套视觉语法，不用每镜重新发明机位；也防止模型把术法场拍成"六个平视中景"。

---

## 六、交付前检查

```text
[ ] 事件主轴能一口气读完？
[ ] 能量账本六项（源/路/蓄/轴/反/留）齐全？
[ ] 六镜职务齐全？每镜一个主视觉任务？有一个奇观镜且能说出对照？
[ ] 释放只有一条主轴？主形没有四面八方随机扩散？
[ ] 施法者有反作用？环境按阶梯反应？远处声音有延迟？
[ ] 宣令只有一句？脸可见、镜头静止、焦点锁死？台词后 VFX 才反应？
[ ] 冲击帧（如有）0.15–0.2s、静态、剪影优先、后果后置？
[ ] 变身/合体有部件映射？所有原部件在场？顺序可读？
[ ] 巨物用了出画/低机位/前景参照/环境反馈？
[ ] 最后一个画面是视觉落点，不是高潮前切走？
[ ] 正文没有用形容词代替因果；每一句都有职务？
```

---

## 七、一句话

**术法场的六镜不是"六个角度拍同一个人"，是"一股能量从哪来、怎么走、在哪爆、留下什么"的六个证据。**

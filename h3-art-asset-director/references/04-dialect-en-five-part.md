# 方言 B · 英文五段式（通用文生图 / H3-Image 无前缀端）

> **什么时候读这份**：目标出图端是**没有内置风格前缀**的通用文生图端，或 H3 自家的图片生成；资产要与 H3 视频提示词共用同一段风格锁；或需要跨风格覆盖。
> **什么时候不读**：目标端是 oldx-3d 那类云端已内置 UE5 3D 动漫 CG 前缀的 3D 应用（走方言 A，`03-dialect-oldx-tag.md`）；要改已有资产图（走方言 C，`05-dialect-h3-edit.md`）；要线稿站位图（`07-template-scene.md` 第十节）。
> **资产类型专属的硬控锚**在 `06`–`09` 四份模板里。这份只管通用写法。

---

## 目录

- [一、这条方言解决什么问题](#一这条方言解决什么问题)
- [二、风格锁：三档原文与逐字复用](#二风格锁三档原文与逐字复用)
- [三、五段结构](#三五段结构)
- [四、按资产角色改写](#四按资产角色改写)
- [五、词汇纪律](#五词汇纪律)
- [六、范例](#六范例)
- [七、自检](#七自检)

---

## 一、这条方言解决什么问题

方言 A（中文高密 TAG）是为「底模 + 云端固定前缀 + 400 字预算」这条通道调出来的。换一条通道，这三个前提都不成立：

| 前提 | 方言 A | 方言 B |
|---|---|---|
| 风格谁负责 | 平台前缀 | **你写的风格锁** |
| 语言 | 中文高密 TAG | 英文叙述句 |
| 字数 | ≤400 字硬上限 | 无硬上限，但每句都要有职务 |
| 结构 | 七层逗号 TAG | 五段 + 数量锁 |

**方言 B 的核心价值**：资产图与 H3 视频提示词**共用同一段风格锁**，两边逐字相同——这是「资产与成片同档同媒介」的唯一可靠做法。

**选方言的判据**：

- 资产要进 H3 槽位，且整集的 H3 视频提示词是英文写的 → **方言 B**（风格锁逐字共用）。
- 用户在 oldx-3d 那类 3D 应用里出图 → **方言 A**。
- 两者都要（同一套资产既要在 3D 应用出图、又要进英文 H3 流程）→ 优先方言 B，因为风格锁是 H3 侧的硬需求；方言 A 的版本另写一份，但**可验证特征与服装结构词必须一一对应**。

---

## 二、风格锁：三档原文与逐字复用

### 2.1 三档首镜锚（延伸自 `h3-director/references/visual-tiers.md` 第六节）

**默认 3DCG 档**：

```text
Fully computer-generated character animation with the sculpted, stylized character design and refined CG finish of FINAL FANTASY VII REMAKE. Preserve the supplied design, age and complexion, with restrained cheek color, coherent sculpted facial volumes through speech and expression, fine controlled skin texture, layered hair clumps and distinct cloth, leather and metal surfaces. The entire image remains an authored 3D animated world, with no live-action face substitution.
```

**游戏内三渲二实机建模档**：

```text
Stylized in-game 3D cel-shaded character model animation with a high-fidelity anime action RPG aesthetic. The character is a dimensional 3D-modeled figure with solid volumetric perspective, clean SDF 2-tone cel-shaded facial lighting with soft ramp transitions, smooth poreless anime skin with restrained cheek color, sculpted 3D hair clumps with a crisp cel-shaded specular highlight band, fine variable-width colored outlines, crisp rim lighting, and hybrid stylized-PBR materials that sharply distinguish metallic trims, sleek leather and structured 3D cloth folds. The entire shot maintains the in-game 3D cel-shaded model identity, distinct from both flat 2D illustration and semi-realistic 3DCG.
```

**真人电影档**：

```text
Shot on 35mm Kodak Vision3 film with an ARRI Alexa 65 camera and Cooke S4 prime lenses, adopting a heavily desaturated, low-saturation cinema color grade, muted slate-grey and pale dusty-amber tones, soft low-contrast diffused lighting, smooth logarithmic highlight roll-off, lifted milky shadows, and fine organic 35mm film grain. Every person on screen maintains a natural matte skin finish with zero oily sheen or plastic glare, youthful supple cheek volume, and a completely smooth, flat nasolabial transition beside the nose and mouth with zero nasolabial folds, zero marionette lines, and zero forehead creases even during crying and speech.
```

**三档绝不混用**：3DCG 不写 SDF / 描线；三渲二不写 FF7RE / 皮下散射；真人不写 CG / cel-shaded。

### 2.2 短版风格锁（来自同源技能 `h3-scene-prompt-director/references/series-workflow.md` 第 1 步，可直接用）

写实电影感：

```text
Photorealistic cinematic film still, live-action film look, natural skin texture with
visible pores, fine vellus hair and real subsurface scattering, subtle lens vignette,
restrained teal-and-slate color grade.
```

2.5D 半写实动漫：

```text
2.5D semi-realistic anime render, cel-shaded volumetric lighting, soft painterly skin
shading, glossy detailed eyes with layered iris highlights, crisp high-frequency fabric
detail, cinematic shallow depth of field.
```

### 2.3 逐字复用规则

1. **风格锁必须是第一句**，不能放到末尾。
2. **一集之内，资产图与视频提示词用同一段，一字不差。**
3. **唯一例外**：资产图是静态棚拍，风格锁里只描述摄影机 / 镜头运动的分句可以删（如具体机型、运镜感）；**渲染媒介、肤质、材质分句必须逐字保留**。
4. **不要让用户照自己的习惯改**——要发给用户的每一张资产提示词，第一句都是同一段。
5. **跨风格覆盖时**走三件套：槽位声明排除旧渲染 → 首句钉死目标风格 → 细节处（皮肤 / 汗 / 液体 / 高光）复述风格（见 `01-h3-principles.md` 7.4）。

---

## 三、五段结构

```text
[1 风格锁]   —— 逐字复用，放在第一句
[2 主体]     —— 年龄、姿态、朝向、四到六个可辨识特征
[3 服装]     —— 写结构，不写形容词（道具卡改写为「材质与部件」）
[4 相机]     —— 焦段、高度、景别边界、景深落点
[5 光线]     —— 光源位置、色温、补光、背景处理
[6 数量锁]   —— exactly one figure / zero human figures / 比例
```

### 3.1 主体：四到六个可验证特征

**可验证** = 眼睛能数出来、能指出左右、能看出形状。

| 强特征（保留） | 弱特征（会被忽略） |
|---|---|
| `a small mole under the outer corner of her left eye` | `beautiful eyes` |
| `a white jade hairpin with short silver tassels, pinned above her right temple` | `ancient-style hair ornament` |
| `off-shoulder neckline, translucent bishop sleeves ending in silver sequinned cuffs` | `a white gauze dress` |
| `dark brown, almost black irises with three-layer highlights` | `a gentle gaze` |

**丢失优先级（丢得最快的排前面）**：

1. 头饰（尤其不在画面中心时）
2. 从头发里长出来的部件（兽耳、鳍耳、呆毛）
3. 发色 + 瞳色
4. 面部特殊标记（痣、疤、异色瞳）
5. 服装标志物（领型、徽章、刺绣）
6. 非人特征（尾、翅、角）

**前两项必须在每一张资产提示词里各提一次。**

**非人特征三件**：位置 + 数量 + 与肢体排他。

```text
A single long whale tail emerges from the base of her spine, curves out to the right across
the frame and stays clearly separate from both legs, both flukes fully visible.
```

### 3.2 服装：写结构，不写形容词

`a white gauze dress` 会变成白裙、浴袍、寝衣，全看模型当天心情。写成结构就不会：

```text
a white off-shoulder chiffon gown with a gathered bodice, translucent bishop sleeves
ending in silver sequinned cuffs, a horizontal waist tie and a floor-length pleated skirt
```

**结构 = 剪裁 + 部件 + 长度。** 能数出来的描述比任何形容词都强。

**同一件衣服在所有资产里必须用同一串结构词**（身份卡、背面卡、变体卡、下游文锚），换一种说法就等于换了一件衣服。

### 3.3 相机：写边界，不写景别名词

```text
85mm equivalent lens, chest height, eye level, three-quarter shot framed from mid-thigh to
above the head, shallow depth of field, her face tack-sharp.
```

`three-quarter shot` 单独写没有约束力，`from mid-thigh to above the head` 才有。

**写法要点**：

- 焦段写 `equivalent lens`（等效焦段），不写机身型号。
- 高度写具体位置（`chest height` / `standing eye height` / `just above the floor`）。
- 裁切写边界（`framed from just below the boots to just above the head`）。
- 景深写落点（`deep depth of field, everything sharp from foreground to far wall`）。

### 3.4 光线：可读优先

写清光源位置、色温、补光、背景处理。

- **身份卡 / 道具卡**：中性棚拍光（`plain dark charcoal seamless studio backdrop, soft white key light from the upper left, cool rim light along the right edge, even fill`）。不要戏剧光。
- **环境卡**：可读的自然 / 人工光，写清方向与落点形状（`daylight entering from the right window wall, falling across the floor in long rectangular patches with window-frame shadows`）。
- **展示型资产**（定场全景、海报）：可以用戏剧光、体积光幕、暗底色光配方。

### 3.5 数量锁

- 人物：`Exactly one figure in the frame.`
- 空镜：`zero human figures`（用 `zero` 不用 `no`）。
- 道具：`Exactly one [object] in the frame, complete from [tip] to [end].`
- 多视图：`render exactly one single figure`（这句写在**下游槽位声明**里；资产图本身要靠版式锚句，见 `06`）。
- **图片生成可以保留肢体数量锁**（静态图比视频更容易崩手）；视频提示词不需要。

---

## 四、按资产角色改写

| 资产角色 | 英文锚句（可直接套用） | 相机 | 光 |
|---|---|---|---|
| **身份卡 · 全身** | `Exactly one figure in the frame, standing upright and facing the camera, arms relaxed at the sides, neutral expression with closed lips, full body visible from boots to the top of the head.` | `85mm equivalent lens, chest height, eye level, full-body shot framed from just below the boots to just above the head, deep depth of field` | `plain dark charcoal seamless studio backdrop, soft white key light from the upper left, cool rim light along the right edge, even fill` |
| **身份卡 · 半身** | `Exactly one figure in the frame, standing upright and facing the camera, neutral expression with closed lips.` | `85mm equivalent lens, chest height, eye level, half-body shot framed from mid-thigh to just above the head, shallow depth of field, the face tack-sharp` | 同上 |
| **四视图** | `A vertical four-view character design sheet in a strict 4:6 split: the upper 40% holds two vertical bust close-ups side by side, front view and profile view; the lower 60% holds two full-body standing views side by side, front view and back view; face, hair and clothing identical across all four views.` | `flat orthographic presentation, even lighting across all four views` | `plain dark charcoal seamless studio backdrop` |
| **背面补充** | `Exactly one figure in the frame, standing upright with the back to the camera, arms relaxed at the sides, full body visible from boots to the top of the head.` | 同全身 | 同上 |
| **近脸补充** | `Exactly one figure in the frame, frontal close-up from the shoulders up, neutral expression with closed lips.` | `100mm equivalent lens, eye level, close-up framed from the collarbones to just above the hair, shallow depth of field, both eyes tack-sharp` | 同上 |
| **环境卡** | `An empty [room] with zero human figures.` + 结构 / 家具 / 光方向 | `24mm equivalent lens, standing eye height, level view facing the far wall, wide shot covering the whole room, deep depth of field, everything sharp from foreground to far wall` | 可读的自然 / 人工光 |
| **道具卡** | `A single complete [object], displayed alone on a plain [colour] seamless studio backdrop, the whole object fully inside the frame with empty margin on all four sides.` | `50mm equivalent lens, slightly above eye level, three-quarter view, deep depth of field, the whole object sharp` | `soft white top-side key light, cool edge light tracing the outline, controlled specular highlights` |
| **姿态卡** | `Exactly one figure in the frame, [pose described joint by joint], plain seamless studio backdrop.` | 明确机位高度（`camera at knee height, looking slightly up`） | 中性棚拍光 |
| **风格板** | `A still-life style frame with zero human figures, built from [palette], [contrast], [light quality].` | 任意 | 写清光质 |

**站位图不走这条方言**（线稿，见 `07-template-scene.md` 第十节）。

---

## 五、词汇纪律

### 5.1 禁空泛词

这些词不构成可执行约束，模型只会按默认理解：

```text
beautiful, stunning, gorgeous, cinematic, dramatic, atmospheric, moody, elegant,
realistic, photorealistic (unless it is the style lock), high quality, masterpiece,
best quality, 8k, ultra detailed, highly detailed, intricate, epic, breathtaking
```

**替代**：把「高级」翻译成可见的东西——`low-saturation teal and slate colour grade`、`weathered dark-gold openwork guard`、`soft white key light with cool rim`。

### 5.2 禁否定祈使

`no` / `without` / `not` 可能被正向采样。改成可见的确定状态：

| 想表达 | 不要写 | 写成 |
|---|---|---|
| 没有人 | `no people` | `zero human figures` |
| 没有雀斑 | `no freckles` | `smooth, even, cool-white skin` |
| 没有剑鞘 | `without a scabbard` | `the bare blade, hilt to tip fully visible` |
| 背景干净 | `no clutter` | `a plain seamless studio backdrop, empty from edge to edge` |

**唯一例外**：三档风格锁原文里自带的 `with no live-action face substitution`、`zero oily sheen` 等分句是逐字锚，原样保留。

### 5.3 画面内文字加英文双引号

不加引号的招牌字几乎全部变乱码。资产图里尽量**不出现文字**；必须出现时用双引号逐字给出：`a wooden signboard reading "夜航星号"`。

### 5.4 不写艺术家名 / IP 名 / 器材型号

把风格转译为具体的形制、材质与光色语言。真人电影档风格锁原文里的机型分句是逐字锚，原样保留；正文里不要再写器材。

### 5.5 「摄像机能不能拍到」测试

每写一句，问一句：**这一句描述的东西，在画面里看得见吗？** 看不见的（性格、身份、权力、情绪）就删掉，或翻译成可见差异（姿态、表情部位、道具、构图）。

---

## 六、范例

### B1 · 身份卡（3DCG 档 · 单张全身立姿 · 2:3 / 3264×4928）

```text
Fully computer-generated character animation with the sculpted, stylized character design and refined CG finish of FINAL FANTASY VII REMAKE. Preserve the supplied design, age and complexion, with restrained cheek color, coherent sculpted facial volumes, fine controlled skin texture, layered hair clumps and distinct cloth, leather and metal surfaces. The entire image remains an authored 3D animated world, with no live-action face substitution.

A woman in her late twenties, standing upright and facing the camera, arms relaxed at her sides, neutral expression with closed lips. Slightly long mid-face with high cheekbones and a narrow chin; close-set eyes under thin arched brows, long upturned dark-brown eyes with a small mole under the outer corner of the left eye; a high straight narrow nose; thin vermilion lips; smooth, even, cool-white skin. Clean jet-black straight hair falling past the shoulder blades, with a dark-gold hair crown pinned above her right temple.

A weathered black long battle dress with a subtle dark woven pattern: fitted bodice with a high collar, long fitted sleeves, a single gilded pauldron on the left shoulder, a cracked white porcelain mask hanging at the right hip, a thin sword sheathed at the left hip, black leather boots reaching mid-calf.

85mm equivalent lens, chest height, eye level, full-body shot framed from just below the boots to just above the head, deep depth of field, the whole figure sharp from head to boots.

Plain dark charcoal seamless studio backdrop, soft white key light from the upper left, cool rim light along the right edge, even fill, the backdrop empty from edge to edge.

Exactly one figure in the frame, standing, full body fully visible.
```

### B2 · 环境卡（3DCG 档 · 16:9 / 5312×3008）

```text
Fully computer-generated character animation with the sculpted, stylized character design and refined CG finish of FINAL FANTASY VII REMAKE. The entire image remains an authored 3D animated world.

An empty open-plan office with zero human figures. Light-grey matte floor tiles whose grout lines converge toward the far wall. A double frosted-glass door of adult height in the centre of the far wall, a full-height window wall along the right side. Two long oak desks with six black office chairs arranged in two rows along their long sides in the left foreground, monitors and file boxes neatly set on the desktops, a north-south aisle left open in the middle. A grey fabric two-seater sofa and a knee-high round coffee table by the window on the right. A floor-to-ceiling white filing cabinet in the left rear corner, a person-height fiddle-leaf fig in the right rear corner. Pale warm-grey walls, recessed cool-white ceiling light strips, polished floor tiles with soft reflections.

24mm equivalent lens, standing eye height, level view facing the far wall, wide shot covering the whole room from the left wall to the window wall, deep depth of field, everything sharp from the foreground desks to the far door.

Daylight entering from the right window wall, falling across the floor in long rectangular patches with window-frame shadows, cool-white ambient fill from the ceiling strips.

Zero human figures, zero animals, zero signage text. Exactly one room.
```

### B3 · 道具卡（3DCG 档 · 1:1 / 4032×4032）

```text
Fully computer-generated character animation with the sculpted, stylized character design and refined CG finish of FINAL FANTASY VII REMAKE. The entire image remains an authored 3D animated world.

A single complete antique sword, displayed alone. A folded steel blade with an ice-crack water-wave forging pattern and a faint cold-blue sheen along the spine, a fine cloud-and-thunder engraved fuller, a weathered dark-gold openwork guard shaped as a crane spreading its wings, a translucent pale-green jade core set in the centre of the guard, a deep-indigo silk-cord wrapped grip, a carved jade pommel with a plain white tassel.

50mm equivalent lens, slightly above eye level, three-quarter view from above, the whole sword centred and fully inside the frame with empty margin on all four sides, deep depth of field, blade tip to pommel sharp.

Plain dark charcoal seamless studio backdrop, soft white top-side key light, cool cyan edge light tracing the blade outline, controlled specular highlights on the guard and the jade.

Exactly one sword in the frame, complete from tip to pommel, zero hands, zero scabbard, zero text.
```

**B2 / B3 的风格锁**做了 2.3 节允许的删减（删掉只与角色表演 / 摄影机有关的分句，保留渲染媒介分句）。

---

## 七、自检

- [ ] 风格锁是第一句，且与项目规格卡里的原文逐字相同。
- [ ] 主体有 4–6 个可验证特征，含头饰与「从头发里长出的部件」（如有）。
- [ ] 非人特征写了位置 + 数量 + 与肢体排他。
- [ ] 服装写结构（剪裁 + 部件 + 长度），没有只写材质形容词。
- [ ] 相机写了等效焦段、高度、裁切边界、景深落点；没有只写景别名词。
- [ ] 光线与资产角色匹配（参考型资产用中性 / 可读光，不用戏剧光）。
- [ ] 数量锁在最后一段；用 `zero` / `exactly`，没有 `no` / `without`。
- [ ] 没有空泛词、没有艺术家 / IP 名、正文没有器材型号。
- [ ] 画面内文字（若有）加了英文双引号。
- [ ] 每句都通过「摄像机能不能拍到」测试。

本地脚本：`python scripts/check_asset_prompt.py --dialect en <提示词文件>`（离线，不联网）。

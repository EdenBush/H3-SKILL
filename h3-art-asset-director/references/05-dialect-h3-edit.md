# 方言 C · H3 图片编辑三段式（资产改造 / 变体 / 合成）

> **来源说明（延伸方言）**：这一份不是两个源 SKILL 的内容，来自同源的 `h3-image-edit-prompt-rewriter`（H3 图片编辑模型，与 H3 视频同底座）。加进来是因为资产工作里「改造已有图」是高频需求，而三段式是这条通道唯一可靠的写法。**如果只想要两个源 SKILL 的内容，删掉这份文件，并在 `SKILL.md` 第五节的方言表里去掉方言 C 那一行即可。**
>
> **什么时候读这份**：用户已有资产图，要改造成另一张资产——换装、换色、补特征、去人物、改成纯色棚拍底、把剧情姿势改成立姿、四视图转单张、角色 + 道具合成。
> **什么时候不读**：从零生成资产（走方言 A 或 B）；要改的是 H3 视频提示词（不在本技能范围）。

---

## 目录

- [一、编辑模型的三个特性](#一编辑模型的三个特性)
- [二、三段式结构](#二三段式结构)
- [三、四种保留关系](#三四种保留关系)
- [四、Subject 粒度与十五类元素](#四subject-粒度与十五类元素)
- [五、五条不可违反的纪律](#五五条不可违反的纪律)
- [六、资产改造的六种常见任务](#六资产改造的六种常见任务)
- [七、六个专属坑](#七六个专属坑)
- [八、画幅](#八画幅)
- [九、输出格式](#九输出格式)
- [十、自检](#十自检)

---

## 一、编辑模型的三个特性

1. **它对「否定」没有独立处理分支。** `不要` / `no` / `without` 不会进入负向压制，只是普通文本，甚至可能被正向采样。**所有约束都必须写成可见的确定状态。**

   | 想表达 | 写成 |
   |---|---|
   | 不要原图的文字 | `the surface is plain and unlettered` |
   | 不要换脸 | `her face matches <Picture 1> exactly` |
   | 不要多一个人 | `exactly one person in the frame` |

2. **它对「保留」是默认弱约束。** 你不说的地方它就自由发挥。所以**保留必须显式声明**，而且要逐个元素声明，不能一句「其余不变」带过。Part 2 的那一句关系声明，等于给每个元素签一份保留合同。

3. **它对「完整描述」最敏感。** 描述越接近一张成品图的完整视觉事实，执行越稳。但**只准写变更范围内**的东西——写已被判定为「完全保留」的元素，会把它从「保留」降级成「重新生成」，反而变差。这是这条方言最重要的一条纪律。

**一句话**：编辑模型不理解「修改」，它理解「结果」。所有指令都必须先翻译成成品的状态。

---

## 二、三段式结构

提示词永远是这个形状，顺序不能变，**一整段英文，无换行、无小标题、无项目符号**：

```text
Part 1  参考元素定义     每个要保留/借用/改变的元素，给它一个 <Subject N>，并说明它在哪张图
Part 2  目标概述         一句 "The target image ..."，然后每个 Subject 一句关系声明
Part 3  本次变更细节     只写变了的、新增的，以及它们的物理整合后果
```

| 段 | 回答什么 | 允许写多厚 |
|---|---|---|
| Part 1 | 这些东西在源图里是什么 | 够识别即可，不要复述全貌 |
| Part 2 | 目标长什么样，每个元素是留是改 | 概述段一句话，关系段一句一个 |
| Part 3 | 改成了什么，新增了什么 | 可以很厚，但只在变更范围内 |

### 2.1 槽位声明（可选但强烈建议）

在 Part 1 之前，每张图一行「取什么 / 排除什么」，格式同 `01-h3-principles.md` 第八节。多视图设定图必须加 `render exactly one single figure`。

### 2.2 Part 1：参考元素定义

元素在前，来源在后，编号在最后：

```text
The woman in a red coat in <Picture 1> is <Subject 1>.
The pale pink lace bralette in <Picture 2> is <Subject 2>.
```

变体（属性、区域、布局都适用）：

```text
The colour of the cup's body in <Picture 1> is <Subject 1>.
The text block in the upper left of <Picture 2> is <Subject 3>.
```

**三条硬规则**：

1. **必须写 `<Picture N>`，并且逐张列名。** 禁止 `the reference images`、`the previous images`、`all inputs`、`these pictures`、`the two images`。
2. **识别信息够唯一即可，不要复述全貌。** Part 1 是索引，不是图鉴。
3. **可读文字与数据要逐字转录**（单引号包裹，保留原语言与文字系统）。

**禁止结构指令**：`Define <Subject 1> as...`、`Let Subject 1 be...`、`Section 1:`、`Identify...`。

**同一元素跨多图**：用同一个编号，把所有来源图列出来——`The woman shown in <Picture 1> and <Picture 3> is <Subject 1>.`（判定「同一个」的标准是能确信是同一人 / 同一物，不是「看起来有点像」。）

**不该建的 Subject**：目标才有的新元素（没有源，就没有编号）；被彻底删除且不复用的元素；为了凑类型硬造的元素。

### 2.3 Part 2：目标概述 + 关系声明

一句概述，**开头必须是 `The target image`**：

```text
The target image shows <Subject 1> standing in a white studio, wearing <Subject 2> in place of his own clothing.
```

它是一句概述，不是第二份细节描述。写完这句就该进关系声明。

然后每个 Subject **各自独立一句**关系声明，不允许合并：

```text
<Subject 1> is fully preserved.
<Subject 2> is partially preserved; its silhouette and lace trim remain, while its colour changes from mint to deep navy.
```

**完全保留的句子必须「干净」**：

```text
✓ <Subject 1> is fully preserved.
✗ <Subject 1> is fully preserved, with her dark hair, glasses, and neutral expression unchanged.
✗ <Subject 1> and <Subject 2> are both fully preserved.
```

加了补充说明或合并句子，都会把它从「保留」降级为「重新描述」。

### 2.4 Part 3：只写变更

**允许写**：

| 类型 | 例 |
|---|---|
| 源属性变了，写最终外观 | 新的颜色、材质、形状、长度、位置 |
| 新增内容 | 新的背景、新的人物、新的物件、新的文字、新的布局 |
| 物理整合 | 接触、遮挡、投影、反射、光照响应、比例、朝向、透视、解剖、支撑 |
| 被删除区域的正向补全 | 移除某物后，那个位置现在长什么样（写「现在有什么」，不写「没有什么」） |

**禁止写**：

- 已判定完全保留的元素的任何外观（只能用裸 `<Subject N>` 当锚点）
- 部分保留元素中「留下的部分」的外观（Part 1 已经记过了）
- 没有变化的背景、光照、画风、画质描述（为了「让段落完整」而加的填充）
- 结构指令、章节名、项目符号、推理过程

**正例（完全保留 + 新增物件）**：

```text
The black horse in <Picture 1> is <Subject 1>. The target image shows <Subject 1> beside a newly added luminous pearl. <Subject 1> is fully preserved. The pearl emits a cool glow onto the ground beside <Subject 1>.
```

**反例（把保留内容重写一遍）**：

```text
<Subject 1> is fully preserved. <Subject 1> is a muscular black horse with segmented dark armour and a long mane.
```

第二句是复述，必须删掉。

**网格 / 分栏的写法**：必须明确行列数，并且标明哪个数字是行——`a 2 x 3 (rows x columns) grid` 或 `2 rows and 3 columns`；不写 `a 2x3 grid`。

### 2.5 语言与标点

| 项 | 规则 |
|---|---|
| 描述性文字 | 一律英文 |
| 引用的文字内容 | 用单引号包裹，保留原语言与脚本 |
| 用户要求新写的文案 | 用用户指定的语言，同样用单引号 |
| 多行文字 | 按阅读顺序逐个单引号串行写出，用散文说明换行位置，不插入真实换行 |
| 段落 | 一整段，无真实换行 |

---

## 三、四种保留关系

| 关系 | 判定 | 句式 |
|---|---|---|
| **完全保留** | 身份、外观、数量、姿态、位置、拓扑、角色全都没变 | `<Subject N> is fully preserved.` 独立成句，不加任何补充 |
| **部分保留** | 还能认出来，但至少一个相关属性变了 | 写清留了什么类别、变了什么类别，给「从 A 变成 B」的具体关系 |
| **属性转移** | 某个源属性被复制到另一个载体上 | 点名源 Subject、被转移的属性、目标载体 |
| **弱引用** | 只借一种笼统的气质 / 风格 / 配色逻辑，不要求精确匹配 | 点名借的是什么，说明新设计可以在哪里自由变化 |

### 3.1 判定树（按顺序问，遇到「是」就停）

```text
1. 这个元素整体没变吗？
   （身份、外观、数量、姿态/状态、位置、拓扑、在目标里的角色，全部未变）
   → 是：完全保留

2. 变的只是它的某个属性被搬到了别的地方吗？
   （它自己没动，是它的颜色/材质/风格被复制到另一个载体上）
   → 是：属性转移（并把那个属性单独定义成一个 Subject）

3. 还能认出来是它，但至少一个相关属性变了吗？
   → 是：部分保留

4. 只剩一种笼统的气质/风格/配色逻辑被借用吗？
   → 是：弱引用
```

**第 1 步和第 3 步的分界很关键**：任何一个相关属性变了，就不是完全保留。位置挪了一厘米也算。

### 3.2 容易误判的三种情况

| 情况 | 判定 |
|---|---|
| 元素没动，但因为换背景而多了一圈新投影 | **部分保留**（投影是它外观的一部分） |
| 元素没动，但被新物件遮住一角 | **部分保留**（遮挡改变了可见外观） |
| 元素没动，整体画幅变了导致它在画面里的占比变了 | 看情况——只是画幅裁切、元素本身没被重绘，可以算完全保留；为了适配画幅重新构图了，判部分保留 |

### 3.3 母不能全留，除非子也没动

```text
✗ <Subject 1>（整个人）is fully preserved.  ← 但她的衣服 <Subject 2> 换了
✓ <Subject 1> is partially preserved; her identity, pose and everything except the garment remain, while the garment changes to <Subject 2>.
```

### 3.4 属性转移：把属性单独定义

```text
✓ The colour of the cup's body in <Picture 1> is <Subject 1>.     ← 属性独立
✓ The coat in <Picture 2> is <Subject 2>.                          ← 载体独立
```

**只转移被点名的属性**：转移了颜色，就不要顺手把材质、光照、形状也搬过去。

### 3.5 弱引用：说清两件事

```text
<Subject 1> serves as a weak palette reference for the new composition; related colours are redistributed among geometric blocks, with freely adapted proportions and placement.
```

必须说清：**借的是什么**、**新设计可以在哪里自由变化**。

**与属性转移的区别**：属性转移必须精确匹配；弱引用只要求「同一种感觉」。判定靠**用户怎么用这个参考**，不是靠这个属性叫什么名字。

---

## 四、Subject 粒度与十五类元素

**唯一可操作的判据**：

> 这个部件需要**自己的保留 / 变更判断**吗？需要，就单独一个 Subject；不需要，就别拆。

| 情况 | 处理 |
|---|---|
| 人整体穿一件衣服，衣服要换 | 人一个 Subject，衣服一个 Subject |
| 人整体不动，只有手抬起 | 人一个 Subject（姿态是一个属性，不需要把手拆出来） |
| 衣服换了，同时衣服的颜色来源是另一个图 | 颜色单独一个 Subject |
| 一个人的脸换、发型留 | 脸一个、头发一个，或人一个 + 说明只变脸（看是否需要分别判定） |

**不要**把普通人机械拆成「脸、头发、手、每件衣服、每个配饰」——它们一起动，就没有独立判断的必要。

### 4.1 十五类可识别元素

| # | 类型 | 什么时候需要独立编号 |
|---|---|---|
| 1 | 实体 | 人、动物、物件、服装、配饰、道具、车辆、家具被保留 / 替换 / 转移 |
| 2 | 场景 / 背景 | 房间、风景、街道、台面、建筑被保留 / 替换 / 借用 |
| 3 | 属性 / 风格 | 纹理、材质语言、视觉媒介、设计风格、排版、边框处理 |
| 4 | 共享元素 | 多张图里确信是同一个东西 |
| 5 | 多形态 | 同一设计以实物 / 包装 / 屏幕 / 线稿等多种形态出现 |
| 6 | 图表 / 表格 | 可读数据需要保真或修改 |
| 7 | 密集文字 | 文档、海报、菜单、字幕组、UI 区域 |
| 8 | 孤立文字 / 水印 | 品牌字、标语、标签、招牌 |
| 9 | 局部区域 | 头发、袖子、轮子、屏幕区域、海报一角、身体部位 |
| 10 | 空间布局 | 取景、画幅、宫格几何、分栏顺序、图文层级 |
| 11 | 颜色 / 调色 / 光照 | 色相、配色、色调、光源方向、冷暖、对比、阴影设计 |
| 12 | 姿态 / 动作 | 源图的姿势、手势、视线、朝向、互动被保留或转移 |
| 13 | 标志 / 图标 | 图形徽标、UI 图标、象形符号 |
| 14 | 内嵌图 / 缩略图 | 源图被完整或裁切地嵌进目标当画中画 |
| 15 | 局部裁切 | 目标是对某个区域的放大或裁切 |

十五类是工具，不是清单。用到的就用，用不到的不许硬造。

---

## 五、五条不可违反的纪律

1. **判定为完全保留后，永不再描写它。** 后续句子里只能出现裸的 `<Subject N>` 作为空间锚点，不许带任何形容词、颜色、材质、形状、部件、姿态。
2. **部分保留的 Subject，Part 3 只写变了的属性**，不复述留下的身份、服装、身体。
3. **文字和数据必须逐字写全**，一次，在 Part 1 记录源状态，在 Part 3 写结果状态。不许用「一段文字」「标题若干」、省略号、`etc.` 代替。
4. **不许把源图内容重新完整描述一遍**来让段落看起来完整。这是最常见的失败，也是把「编辑」退化成「重绘」的直接原因。
5. **不要为了凑类型而制造 Subject。**

---

## 六、资产改造的六种常见任务

**下面每条范例都是一整段**（槽位声明 → Part 1 → Part 2 → Part 3 连成一段），可直接整段复制；不要按段落拆开粘。

### 6.1 换装（身份卡 → 服装变体卡）

```text
Image 1 is a character identity card: use the woman's face, hair, hair ornament and body proportions only, ignore the dark charcoal studio backdrop. Image 2 is a flat-lay garment photo: use the garment only, ignore the plain white product background and the hanger. The woman in <Picture 1> is <Subject 1>. The dark indigo long qipao with dark-gold pattern in <Picture 2> is <Subject 2>. The target image shows <Subject 1> standing upright in a plain dark charcoal studio, wearing <Subject 2> in place of her battle dress. <Subject 1> is partially preserved; her face, hairstyle, hair crown and standing pose remain, while her clothing is replaced. <Subject 2> is partially preserved; its colour, pattern, cut and collar remain, while it is now worn on her body instead of laid flat. The qipao behaves as clothing on her body: the collar closes at the base of her throat, the fabric follows her waist and hips with shallow tension folds, the hem falls to her ankles and the side slit stays closed while she stands still. Dark-brown heeled ankle boots show below the hem. The backdrop is a plain dark charcoal seamless studio, lit by a soft white key light from the upper left with a cool rim light along her right edge. Exactly one figure in the frame, full body visible from boots to the top of the head.
```

**注意**：`<Subject 2>` 判的是**部分保留**而不是完全保留——因为它从「平铺」变成了「上身」，状态变了。

### 6.2 补特征（给身份卡加一颗痣、一枚发簪）

```text
Image 1 is a character identity card: use it as the base image. The woman in <Picture 1> is <Subject 1>. The target image shows <Subject 1> with a small dark mole under the outer corner of her left eye and a white jade hairpin with short silver tassels above her right temple. <Subject 1> is partially preserved; her face, hairstyle, clothing, standing pose and studio backdrop remain, while two new features are added. The mole sits on the skin below the outer corner of her left eye, about the size of a sesame seed, with a soft edge that follows the lighting on her cheek. The hairpin is pinned horizontally above her right temple, its silver tassels hang beside her ear and cast a thin shadow on her hair. Exactly one figure in the frame.
```

### 6.3 改成立姿 + 纯色底 + 中性表情（把剧情图改造成身份卡）

```text
Image 1 is a finished shot: use the woman's face, hairstyle, hair ornament and clothing structure only, ignore the bedroom, the bedding, the moonlight, the camera angle and her lying pose. The woman in <Picture 1> is <Subject 1>. The target image shows <Subject 1> standing upright and facing the camera in a plain dark charcoal studio, arms relaxed at her sides, neutral expression with closed lips. <Subject 1> is partially preserved; her face, hairstyle, hair ornament and clothing structure remain, while her pose changes from lying on her side to standing upright, her expression becomes neutral, and the bedroom is replaced by a studio backdrop. She stands with her weight evenly on both feet, shoulders level, hands relaxed at her sides. Her clothing is re-draped for a standing posture: the skirt hangs straight to her ankles, the sleeves fall along her arms, the waist tie sits at her natural waist. Full body visible from boots to the top of the head, 85mm equivalent lens at chest height, deep depth of field. Soft white key light from the upper left, cool rim light along the right edge, even fill. Exactly one figure in the frame.
```

### 6.4 四视图 → 单张身份卡

```text
Image 1 is a four-view character design sheet: use the character design only, render exactly one single figure, ignore the sheet layout, the four separate views, the bust close-ups, the standing poses, the plain grey studio background. The woman in <Picture 1> is <Subject 1>. The target image shows <Subject 1> standing upright and facing the camera, arms relaxed at her sides, neutral expression with closed lips, full body visible from boots to the top of the head. <Subject 1> is partially preserved; her face, hairstyle, hair ornament, clothing structure and body proportions remain, while the sheet layout is replaced by a single full-body view. 85mm equivalent lens at chest height, eye level, deep depth of field, the whole figure sharp. The backdrop is a plain dark charcoal seamless studio, lit by a soft white key light from the upper left with a cool rim light along the right edge. Exactly one figure in the frame.
```

### 6.5 去人物 / 清场（把带人的场景图改成环境卡）

```text
Image 1 is a scene photo with a person in it: use the room structure, furniture positions and window light only, ignore the person, the person's shadow and the camera angle. The room in <Picture 1> is <Subject 1>. The target image shows <Subject 1> as an empty room with zero human figures. <Subject 1> is partially preserved; its walls, door, window, furniture positions and light direction remain, while the floor area in the centre changes. The floor area in the centre now shows continuous floor tiles with the same grout lines and the same window light patch running across it. Zero human figures, zero animals, zero signage text. 24mm equivalent lens at standing eye height, level view, deep depth of field.
```

### 6.6 合成（角色 + 道具）

```text
Image 1 is a character identity card: use the woman's face, hair, clothing and body proportions only, ignore the studio backdrop. Image 2 is a prop reference photo: use the sword's shape, proportions and surface pattern only, ignore its plain background and studio lighting. The woman in <Picture 1> is <Subject 1>. The sword in <Picture 2> is <Subject 2>. The target image shows <Subject 1> standing upright in a plain dark charcoal studio, holding <Subject 2> in her right hand at her side. <Subject 1> is partially preserved; her face, hairstyle, hair crown, clothing and standing pose remain, while her right hand now holds a sword. <Subject 2> is partially preserved; its blade shape, guard, grip and surface pattern remain, while it is now held upright in her right hand with the tip pointing down. Her right hand closes around the grip with the knuckles aligned to the guard, the blade hangs vertically beside her right leg with the tip two centimetres above the floor, and the blade casts a thin shadow on the floor. Exactly one figure and exactly one sword in the frame.
```

---

## 七、六个专属坑

| 坑 | 处理 |
|---|---|
| **角色设定图是多视图** | 必须写 `render exactly one single figure`，并**逐项**排除分栏、细节裁切块、尺子、标签、水印、纯色背景、投影。只写 `ignore the layout` 压不住 |
| **写实参考 + 2D 目标（或反之）** | 三件套：槽位排除渲染风格（点名 `photorealistic rendering and skin texture` 或 `lineart, flat shading, cel-shaded skin`）+ 首句钉死目标风格 + 细节处（皮肤 / 汗 / 液体 / 高光）复述风格 |
| **画面内的文字** | 放进单引号，并且逐字给出；不加引号的字会变乱码。不想要任何文字时写正向状态 `the surface is plain and unlettered`，而不是 `no text`。产品图上的品牌字吸附力极强，必须在排除句里点名 |
| **产品平铺图 → 穿在身上** | 必须写落点 + 受力 + 形变（肩带压痕、腰边被撑紧、布料在身体比它宽处起皱），否则布料会浮着。收尾补一句 `Nothing floats and nothing hangs loose.` |
| **性别 / 体型被「修正」** | 身体必须独立成段，把体型特征写成具体形状；锁句再补一次。眼镜、发型是最强的双重锚点，不要漏 |
| **可数物不锁数量** | 每个可数物在锁句里用 `exactly` 数一遍；服装不要合并成一件 |

**抽象风格词要换成可拍摄的物理描述**：

| 别写 | 写成 |
|---|---|
| `anime style` | `clean ink linework, flat cel-shaded colour, two-tone shadow shapes` |
| `cinematic` | `one soft key light from the upper left, deep shadow falloff, shallow depth of field` |
| `photorealistic` | `visible fine skin texture, soft subsurface scattering, natural lens falloff` |
| `high quality` | 删掉，换成具体的光、材质、细节要求 |

**否定式措辞的例外**：描述一个**可见的确定状态**时可以用 `without`，比如 `her upper body is bare, without any garment above the waist`——因为这句话能被摄像机验证。

---

## 八、画幅

画幅是**成品图的画布比例**，不是提示词的气质。它必须比正文先定。

**优先级**：

```text
用户明确选的比例  >  指令里写明的目标比例/尺寸  >  主参考图的比例  >  16:9
```

- 用户明确选了具体比例：直接照抄。
- 用户选 adaptive：先看指令有没有写明最终画幅；没有就找**主参考图**（被编辑的底图 > 整体构图锚点；只提供身份、物件、颜色、风格的图不决定画幅），照抄它的比例；都没有则 `16:9`。
- 比例变化可算时：`目标比例 = 参考比例 × 宽度缩放 / 高度缩放`，化成最简整数比。

**输出**：单独给一行 `W:H`，两个正整数、无空格、最简整数比；**永不输出 `adaptive`**。

**资产改造的默认画幅**（与 `03-dialect-oldx-tag.md` 第十二节一致）：

| 目标资产 | 画幅 |
|---|---|
| 单张身份卡（全身） | `2:3` |
| 单张身份卡（半身）/ 近脸 | `3:4` |
| 四视图 | `9:16` |
| 环境卡 | `16:9`（宽幅空间 `21:9`） |
| 道具卡 | `1:1` / `9:21` / `1:3` / `16:9` |

**正文必须与画幅自洽**：如果画幅变化导致了重新构图，相关 Subject 就不能说「完全保留」；如果只是裁切 / 扩展、元素本身没被重绘，可以判保留，但要在概述里说清「画布扩展 / 裁切」这件事。

---

## 九、输出格式

**默认格式（对话里直接用）**：

1. **中文标题 + 一句本条的关键判断**（哪些元素留、哪些改、最容易崩的是哪一处）。
2. **素材分工表**：编号 / 提供什么 / 必须排除什么。
3. **提示词代码块**：一段连续英文，无换行、无小标题、无项目符号。
4. **画幅**：`W:H`。
5. **崩点表**：现象 / 修法，3 条左右，只写本条特有的。
6. 可选：一句收尾提问，给两个具体选项。

语言：**描述正文英文，其余中文。**

**两字段 JSON 模式**（仅当用户的工具需要两字段时）：

```json
{"expanded_caption":"...","target_aspect_ratio":"16:9"}
```

caption 内部要出现 ASCII 双引号时必须序列化为 `\"`；按本方言的写法，文字一律用单引号，从根上避免这个问题。

---

## 十、自检

- [ ] Part 1 每个元素都带了 `<Picture N>`？有没有模糊指代（`the images` / `all inputs`）？
- [ ] Part 2 以 `The target image` 开头？
- [ ] 每个 Subject 恰好一句关系？
- [ ] 完全保留是不是标准短句、无补充、无合并？
- [ ] Part 3 有没有一句在重写保留内容？
- [ ] 完全保留的 Subject 在 Part 3 是不是只以裸 token 出现？
- [ ] 新增内容够不够厚（能不能照着画出来）？
- [ ] 文字 / 数据是否逐字写全、未翻译不该翻译的部分？
- [ ] 全文是不是一整段、无结构词、无换行？
- [ ] 多视图设定图有没有 `render exactly one single figure` + 逐项版式排除？
- [ ] 跨风格的三件套齐了吗？
- [ ] 平铺图转上身的每件单品，落点和形变写了吗？
- [ ] 可数物是否用 `exactly` 数过？
- [ ] 有没有残留的抽象风格词、否定式措辞？
- [ ] 画幅是否与正文自洽？

本地脚本：`python scripts/check_asset_prompt.py --dialect edit <提示词文件>`（离线，不联网）。

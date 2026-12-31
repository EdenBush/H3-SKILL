# 核对与交接：图出来之后，资产才算做完

> **什么时候读这份**：资产图已经出好（用户把图发回来，或用户说「出好了」），要核对、要改身份锁；或者资产要交进 H3 槽位，要写声明句与上传顺序。
> **不在这份里**：从环境卡读节点表的五步（`07-template-scene.md` 10.2）、覆盖与假设的写法（`07-template-scene.md` 2.4）、各类资产自己的出图核对项（`06`–`09` 各份末节）。
> **填空模板**：`templates/verification-table.md`、`templates/identity-lock.md`、`templates/delivery-sheet.md`。

---

## 目录

- [一、出图核对：先做差异表，再写任何下游提示词](#一出图核对先做差异表再写任何下游提示词)
- [二、差异怎么处理：改锁、改钩子，还是重出](#二差异怎么处理改锁改钩子还是重出)
- [三、反向修正：把差异写回身份锁与剧本](#三反向修正把差异写回身份锁与剧本)
- [四、H3 槽位交接：上传顺序与声明句](#四h3-槽位交接上传顺序与声明句)
- [五、Ref2VA 六段壳的 retention 写法](#五ref2va-六段壳的-retention-写法)
- [六、交接块模板](#六交接块模板)
- [七、自检](#七自检)

---

## 一、出图核对：先做差异表，再写任何下游提示词

图一到手，**先做一张差异表，再写任何一条下游提示词。**

### 1.1 四列

| 项 | 提示词假设 | 实际资产 | 处理 |
|---|---|---|---|
| 女裙结构 | 五层垂坠纱 + 袖口银丝边 | 一字肩 + 半透灯笼纱袖 + 银亮片袖口 | 按实际重写 |
| 瞳色 | 浅琥珀 | 深棕近黑 | 按实际重写 |
| 发簪位置 | 左耳上方 | 右侧太阳穴上方 | 按实际重写 |
| 男主手部 | 右手虎口旧疤 | —— 没有 | 删掉，改钩子 |
| 男主颈侧 | 未提 | 右侧颈部一颗小痣 | 加进身份锁 |

### 1.2 判据

> **凡是「我写了但不确定它画出来了」的特征，都算未核实。**

只有眼睛数出来的才算：几层纱、几个袖口、痣在左还是右、簪子在哪个太阳穴上方、瞳色是琥珀还是深棕。

**「应该画出来了吧」不是核实。** 提示词里写了、图上没看见，就按「没有」处理。

### 1.3 不核对的代价

一条提示词里，注意力预算是有限的。你花在「压一个不存在的特征」上的那部分，就是从「保住真脸」那里挪过去的。

后果是**每条都差一点**：脸型偏一点、衣服质感差一点、痣的位置飘一点。累积三集之后，观众会说「这两个人好像不是同一个人」。

---

## 二、差异怎么处理：改锁、改钩子，还是重出

不是所有差异都值得重出一张图。按**差异的性质**分三类：

| 差异性质 | 例子 | 处理 | 为什么 |
|---|---|---|---|
| **可验证特征与提示词不符** | 发簪在右不在左、瞳色偏深、没有虎口疤 | **不重出**：按实际改身份锁；钩子落在不存在的特征上就改钩子 | 图本身干净，只是和我们的假设不同；重出只是换一个随机结果 |
| **职责污染** | 身份卡带姿势 / 带环境 / 带戏剧光；环境卡里有人；四视图版面没压住；道具卡分屏 | **必须重出** | 污染会**每一镜复现**——她每镜都往床上躺、每镜背景都是那个房间 |
| **风格 / 媒介漂移** | 场景图纯写实、角色图纯 2D；动漫脸配真人毛孔 | **必须重出** | 风格会渗进整集；而且资产之间不同档，后面每条提示词都在互相打架 |

**顺序**：先看有没有职责污染与风格漂移（有就重出，别往下走）；都没有，才进入第三节的改锁。

**重出时保留什么**：用户那张图里的可验证特征（发型结构、标志物、配色关系）抄进新提示词；姿势、构图、光、环境一律不带。

---

## 三、反向修正：把差异写回身份锁与剧本

核对出来的每一个差异，有两个去处：

1. **写进身份锁清单**（后面每条提示词从这里抄）
2. **用来改剧本钩子**（如果原本的伏笔落在了一个不存在的特征上）

### 3.1 原则

> **用资产里已经存在的东西做钩子，不要凭空加设定。**

原来写「虎口的疤」，实际没有疤但有颈侧的痣，就改成「这颗痣，我数过三年」——改完之后反而更强，因为颈侧比虎口私密，而且那颗痣在参考图里真的存在，每一帧都会画出来。

**反过来不成立**：不要因为剧本需要某个特征，就去给资产强加它（图里没有的东西，文字压不住）。

### 3.2 身份锁的写法

身份锁是**可验证特征的清单**，每行一项，写清「是什么 + 在哪 + 左右 / 数量」。格式见 `templates/identity-lock.md`。

```text
女主身份锁（按实际资产写，后续每条提示词从这里抄）
1 发型    乌黑直发及背，无刘海
2 头饰    暗金发冠，右侧太阳穴上方
3 标志痣  左眼外眼角下方一颗小痣
4 瞳色    深棕近黑
5 服装    黑色长款战裙：立领、修身长袖、左肩单侧鎏金肩甲、右腰悬白瓷面具、左腰佩细剑、黑色中筒皮靴
6 体型    肩窄腰细，身高约七头身
```

**写法纪律**：

- 只写图里**真的画出来**的东西；没核实的不写。
- 位置写清左右（画面左右 / 角色左右要统一，本技能统一用**角色自身的左右**）。
- 服装写结构词，不写形容词（`一字肩 + 半透灯笼纱袖 + 银亮片袖口`，不写 `仙气白纱裙`）。
- 同一件衣服在所有资产与下游文字里用**同一串结构词**。

---

## 四、H3 槽位交接：上传顺序与声明句

### 4.1 上传顺序就是声明里的编号

- `Image 1` 指**第一个上传的文件**，不是文件名，不是你心里的顺序。
- 声明写完再发现顺序错了，整条提示词的槽位会全部反转，而画面「看起来好像也对」。
- **改顺序之后必须回头改声明。**

**实用做法**：交付里明确写出「上传顺序：A → B → C」，让用户照着传。

### 4.2 资产专用声明句（三字段壳）

声明句固定放在提示词最前面，每张图一行。**每张图都要有一行，空槽位也要写 `Image N is unused — ignore it entirely.`**（空着不声明，模型会去找点什么来填，通常是凭空造一个人。）

| 资产 | 声明句（直接复制，按实际编号替换） |
|---|---|
| **身份卡（单张立姿）** | `Image 2 is the identity card for <Subject 1>: use her face, hairstyle, hair ornament, beauty mark and clothing structure only — it supplies identity, not composition.` |
| **四视图** | `Image 2 is a multi-view character design sheet for <Subject 1>: use the character design only, render exactly one single figure, ignore the sheet layout, the four separate views, the bust close-ups, the standing poses, the plain grey studio background and the studio expression printed on the sheet.` |
| **背面 / 近脸补充卡** | `Image 3 is the back-view identity card for <Subject 1>: use the back of her head, hairline, shoulder line and the back of her garment only — it supplies identity, not composition.` |
| **降级素材**（真人照片 / 二维立绘 / 别的角色） | `Image 2 supplies the clothing structure and colour relations only — ignore its face, identity, hairstyle, rendering style, skin texture, watermark and all overlaid text.` |
| **环境卡** | `Image 1 supplies the room as a three-dimensional space — where the lattice door, the window wall, the desk and the bed stand, and which direction the moonlight enters from — while the camera position for this shot comes entirely from the CAMERA section below. It holds zero people in it, derive zero figures from it.` |
| **两张环境卡（同一空间的两个朝向）** | `Image 1 and Image 2 are two opposite camera positions inside one single room on one single night: treat them as the two halves of the same space and keep them apart, holding each to its own shot.` |
| **站位图** | `Image 3 supplies the top-down x/y layout of the furniture nodes and standing positions only; copy zero of its lighting, materials, rendering style and camera angle.` |
| **道具卡** | `Image 4 is the prop reference for the sword: use its shape, proportions and surface pattern only — ignore its plain studio backdrop and studio lighting. Its size and the grip are given in the text below.` |
| **姿态卡** | `Image 3 supplies the posture and the camera height only — ignore its face, identity, clothing, background, rendering style and watermark.` |
| **风格板** | `Image 5 supplies the color palette, contrast and light quality only — ignore its subject entirely, do not copy its composition or any person in it.` |
| **特效造型卡** | `Image 4 supplies the primary form, the three-band colour and the edge material of the effect only — ignore its backdrop and its framing; the effect is re-generated inside this shot's own lighting.` |
| **成片锚点** | `Image 6 supplies the current visible state only — pose, hands, gaze, light falloff, wardrobe — and copy zero of its framing and zero of its camera position.` |
| **旧成片降级为色调** | `Image 4 supplies the color grade only — copy zero of its composition, zero of its camera position, zero of its subject placement and zero of its foreground hand.` |
| **空槽位** | `Image 3 is unused — ignore it entirely.` |

### 4.3 交接时必须一起说清的四件事

1. **上传顺序**（`Image 1` = 第一个上传的文件）。
2. **每张图的声明句**（上表）。
3. **画外角色**：这一镜里完全不在画内的角色**不传身份卡**，正文也不写他的名字；只有一块身体入画（肩 / 手 / 后脑）才传，且只锁那一块。
4. **崩点表**：3 条左右，只写这套资产特有的。

### 4.4 崩点表（资产交接常见）

| 现象 | 修法 |
|---|---|
| 镜头被拉回环境卡的构图 | 环境卡声明补 `copy zero of its camera angle`；本镜 CAMERA 里写死机位 |
| 脸被平均成「谁也不像」 | 同一角色只传一张身份卡；状态图最多再一张；删掉职责重叠的那张 |
| 背景里凭空多出一个人 | 环境卡声明补 `it holds zero people in it, derive zero figures from it`；画外角色不传身份卡 |
| 四视图输出成三联排 | 加 `render exactly one single figure` + 逐项排除版面 |
| 道具浮在身上 / 大小不对 | 道具卡只提供形状；大小与握法写文字，或另做握持参考 |
| 服装软化成睡衣 / 浴袍 | 身份锁写结构词（剪裁 + 部件 + 长度），不写材质形容词 |
| 两张环境卡被合并成一个不存在的房间 | 声明「同一空间的两个反向机位，各自只用在自己的镜头」 |

**张数纪律**（详见 `01-h3-principles.md` 第六节）：2–3 张是稳定区；4–5 张要管纪律；6 张准备删；7+ 别放。删的顺序：职责重叠的 → 文字可替代的 → 状态图 → 服装图 → 身份图。

---

## 五、Ref2VA 六段壳的 retention 写法

**只有走 Ref2VA 六段壳（`subject_definitions` / `summary` / `retention_analysis` / `detailed_description` / `overall_soundscape` / `non_diegetic_music`）时才有这一节。** 三字段壳的等价做法就是第四节的声明句 + 一句钉死机位。

**选壳**：主体 1–2 个、图 ≤4 张 → 三字段壳；3 个以上主体、或身份混合反复出现 → 六段壳。

### 5.1 固定枚举，不自创

四级保留 + 一条排除：`fully_preserved` / `partially_preserved` / `attribute_transfer` / `weak_reference` + `strictly_avoided`。

> **铁律：一份参考里既有你要的、又有你不要的，就永远不要标 `fully_preserved`。**
> **选级别口诀：选能满足目标的最窄那一级。**

（音频另有 `fully_copy` / `partially_copy` / `reference`；资产阶段不涉及声音。）

### 5.2 各类资产的 retention

| 资产 | `retention_analysis` 写法 |
|---|---|
| **身份卡** | `fully_preserved — facial identity, hairstyle, hair ornament, beauty mark, clothing structure locked to <Picture N>` |
| **四视图** | `partially_preserved — character design (face, hairstyle, hair ornament, clothing structure, body proportions) locked to <Picture N>. strictly_avoided — sheet layout, the four separate views, the bust close-ups, the studio background, the studio expression.` |
| **环境卡** | `weak_reference — room structure, furniture positions, light direction only. strictly_avoided — camera angle, framing, colour grade, any figure.` |
| **站位图** | `partially_preserved — top-down x/y layout of the furniture nodes and standing positions. strictly_avoided — lighting, materials, rendering style, camera angle.` |
| **道具卡** | `partially_preserved — shape, proportions, surface pattern. strictly_avoided — studio backdrop, studio lighting, camera angle.` |
| **姿态卡** | `partially_preserved — posture and camera height. strictly_avoided — facial identity, clothing, background, rendering style.` |
| **风格板** | `weak_reference — palette, contrast, light quality. strictly_avoided — subject, composition, framing.` |
| **特效造型卡** | `partially_preserved — primary form, three-band colour, edge material. strictly_avoided — backdrop, framing.` |
| **成片锚点** | `partially_preserved — pose, hands, gaze, light falloff, wardrobe, prop positions. strictly_avoided — framing, camera position, shot size.` |
| **降级素材** | `attribute_transfer — clothing structure and colour relations. strictly_avoided — facial identity, rendering style, skin texture, watermark.` |

**身份卡为什么可以标 `fully_preserved`**：它是唯一本来就中性的资产——立姿、纯色底、中性棚拍光没有叙事价值，不会被偷渡。其余资产都带着「要的 + 不要的」，一律按最窄一级标。

**四视图为什么不能标 `fully_preserved`**：版式、四个视图、胸肩特写本身就是你不要的部分——同一份参考里既有要的又有不要的，按铁律走 `partially_preserved`。四视图本来就是高危素材（`01-h3-principles.md` 7.2），能换成单张身份卡就别用它。

**环境卡必须是 `weak_reference`**：给它 `fully_preserved` 等于主动把它声明成「构图锚」，镜头会被持续拉回那张图的构图。

### 5.3 互斥绑定：每份素材只做一件事

在 `subject_definitions` 或 `summary` 里**用一句话完成绑定**，然后只在 `retention_analysis` 里展开，**不要在每个镜头里反复重新描述素材职责**。

```text
<Picture 1> is the sole source of facial identity, hairstyle and clothing structure for <Subject 1>. <Subject 1>'s face, hair and wardrobe are strictly locked to <Picture 1>; no facial features are inherited from any other reference.
<Picture 2> supplies the room as a three-dimensional space only; it does not provide framing, camera position or any figure.
```

---

## 六、交接块模板

```text
■ H3 槽位交接
  上传顺序：C → A → B（Image 1 = C 环境卡·床头侧，Image 2 = A 女主身份卡，Image 3 = B 男主身份卡）
  画外角色：这一镜只有她在画内；他不传身份卡，正文不写他的名字。

  Image 1 supplies the room as a three-dimensional space — where the bed, the gauze curtain, the candle stand and the window wall stand, and which direction the moonlight enters from — while the camera position for this shot comes entirely from the CAMERA section below. It holds zero people in it, derive zero figures from it.
  Image 2 is the identity card for <Subject 1>: use her face, hairstyle, hair ornament, beauty mark and clothing structure only — it supplies identity, not composition.
  Image 3 is unused — ignore it entirely.

  崩点表
  · 镜头被拉回环境卡构图 → 环境卡声明补 copy zero of its camera angle，本镜 CAMERA 写死机位
  · 脸被平均 → 同一角色只传一张身份卡
  · 背景多出一个人 → 环境卡声明补 it holds zero people in it, derive zero figures from it
```

**六段壳版本**把三行声明句换成 `subject_definitions` + `retention_analysis`（按 5.2 表）。

---

## 七、自检

- [ ] 差异表做完了；每一行都有「处理」，没有一行留着「应该没问题」。
- [ ] 「我写了但不确定画出来了」的特征，全部按「没有」处理。
- [ ] 职责污染与风格漂移的图已经重出，没有带病往下走。
- [ ] 身份锁只写图里真的画出来的东西；位置写了左右；服装写结构。
- [ ] 落在不存在特征上的剧本钩子已经改掉。
- [ ] 上传顺序写明了，且与声明句里的 `Image N` 一一对应。
- [ ] 每张图都有一行声明句；空槽位写了 `is unused — ignore it entirely.`。
- [ ] 环境卡声明里有 `copy zero of its camera angle`，或写明「机位由本镜 CAMERA 段决定」（三字段壳）；六段壳里是 `weak_reference`。
- [ ] 环境卡声明里有 `it holds zero people in it, derive zero figures from it`。
- [ ] 四视图声明里有 `render exactly one single figure` + 逐项版式排除。
- [ ] 画外角色没有传身份卡。
- [ ] 崩点表 3 条左右，只写这套资产特有的。

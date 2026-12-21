# Coser 导演工作流：读图、定题、五层设计

本文件解决“怎么从一张 Cosplay 照片推导出一整套电影剧照设计”，而不是套通用风格模板。

---

## 一、读图三清单

### 锚点清单

逐项看，不要漏：

- 角色/IP：能否认出（花火、Saber、僵尸娘、修女、精灵、芭蕾少女……）
- 脸与发型：发色、刘海、呆毛、双马尾、猫耳、头纱、皇冠、瞳色、妆容
- 服装结构：旗袍、汉服、盔甲、修女裙、芭蕾裙、和服、制服、披风
- 核心道具：符盘、煤油灯、铁链、长剑、面纱、翅膀、伞、怀表
- 姿势与机位：坐姿、交叠双腿、伸手、仰拍、俯拍、回眸、半躺
- 表情基调：冷艳、甜笑、厌世、空洞、挑衅、悲悯

### 缺陷清单

- 环境：漫展、商场、仓库、栏杆、路人、灯架、海报、垃圾桶
- 光线：顶光、平光、闪光灯直打、棚拍感、背景过亮
- 材质：廉价化纤、塑料盔甲、玩具武器、假发毛躁、亮片塑料反光
- 人物：油光、宽脸、脏眼妆、呆滞眼神、僵硬剪裁、淤青

缺陷只进 `ignore`。正文里不要写“没有路人”“不要原背景”，改写新场景和 `Exactly one person in the frame`。

### 故事钩子

从原图挑 2–4 个符号道具，升格成故事装置：

| 原图道具 | 升格后 |
|---|---|
| 煤油灯 | 黑暗教堂里的唯一光源 |
| 符盘、黄符 | 义庄入口、纸钱、绿鬼火 |
| 铁链 | 哥特教堂、地下圣堂 |
| 长剑 | 剑栏之战、残破古战场、插地残剑 |
| 面纱 | 深宫、月夜竹林、半遮面的神女 |
| 翅膀、芭蕾裙 | 纸扎人、冥婚、中式老宅 |
| 尾巴、枪 | 赛博追杀、废土、故障艺术 |

**道具升格**让场景从原图长出来，而不是硬贴一个漂亮背景。

---

## 二、媒介光谱定位（定题之前先做）

在定类型片之前，先定媒介档位。用户说“要质感”时，第一步不是挑风格词，而是判断他要的是哪一档媒介。选错档位，后面全白做。

六档速查（详见 `medium-spectrum.md`）：

| 档位 | 用户信号词 |
|---|---|
| M1 纯 2D 平涂 | 二次元、P站、平涂、动漫感 |
| M2 2.5D 厚涂 CG | 厚涂、油画笔触、板绘、画出来的 |
| M3 干净板绘 CG | 笔触干净、电脑绘画、数位板绘 |
| M4 3D 游戏渲染 | 3D建模、游戏渲染、UE5、联名皮肤 |
| M5 实拍精修 | 实拍、棚拍、真实感、商业精修、高P |
| M6 电影胶片做旧 | 电影感、胶片、做旧、氛围、故事感 |

规则：
- 用户给了具体画风词，直接对号入座。
- 用户只说“要质感/高级”没给方向，默认 M6。
- 用户说“写实与 CG 融合”“像实拍但经过 CG 后期”，用 M5 打底 + M2/M3 后期质。
- 一个画面只站一个主档位，STYLE LOCK 第一个词组必须是这个档位的媒介词。
- 用户用过“神级公式”“那套规则”“对味的那套”，直接调 `style-lock-presets.md` 的公式 A/B。

---

## 三、类型片与主题名

先定一个类型片，再起主题名。一个画面只允许一个主类型片。

| 类型片 | 适合的角色/道具 | 主题名例子 |
|---|---|---|
| 港风暗黑志怪 | 僵尸、符纸、中式服装 | 港风暗黑志怪·义庄魅影 |
| 暗黑哥特、圣堂 | 修女、十字架、铁链、提灯 | 暗黑圣堂·提灯者的晚祷 |
| 冷峻硬核动作 | 特工、皮衣、刀、枪、雨夜 | 冷夜孤影·极简硬核杀手 |
| 史诗历史 | 骑士、王冠、长剑、盔甲 | 剑栏之战·王者的黄昏 |
| 中式民俗恐怖 | 中式服装、纸扎、老宅、冥婚 | 纸嫁衣·幻梦新娘的夺魂舞 |
| 旧胶片奇幻 | 精灵、花、温室、薄纱 | 旧日幻境·胶片里的精灵 |
| 日系复古未来 | 女仆、霓虹、街头、夏日 | 90 年代赛博夏日·元气女仆的旧梦 |

主题名格式：`四字意象·身份或动作`。名字要能让画面一眼成立。

如果角色是可识别的 IP，可以借用其世界观母题（骑士王对应剑栏之战，假面愚者对应祭典与血月，僵尸娘对应义庄），但不要改人物身份和服装设计。

---

## 四、五层设计

### 0. 机位与镜头语言

用户说“从画师/摄影师角度构思镜头语言”“摄像机放在地面”“更有透视感”时，先定机位再定场景。机位决定透视和力量关系，是设计感的主要来源。

| 机位 | 英文 | 效果 |
|---|---|---|
| 地面仰拍 | `extreme ground-level worm's-eye view` / `camera placed directly on the floor looking steeply upward` | 透视夸张、压迫感、女王/BOSS 视角 |
| 低机位 POV | `extreme low-angle POV shot` | 代入被俯视者的视角 |
| 强透视前伸 | `extreme foreshortening, the hand reaching toward the viewer` | 手/脚冲向镜头，主导前景 |
| 特写 | `close-up shot, clearly showing the face` | 看清表情与眼妆 |
| 侧逆光抓拍 | `candid handheld shot` | 去掉影楼摆拍感 |

写机位时至少交代：摄像机在哪、朝哪看、透视结果。例如“摄像机放在浴缸地面，陡峭向上仰拍，脚底因强透视主导前景”。

### 1. 场景

1 个地点 + 3–5 个可见道具 + 1 个动态元素。

- 地点：废弃义庄、哥特教堂、残破古战场、月夜竹林、旧温室、民国老宅走廊。
- 道具：红灯笼、白纸灯、破对联、生锈铁链、残剑、石灯笼、纸钱、青石板。
- 动态：雾、纸灰、飞灰、雨、飞蛾、尘埃、火苗、飘落的花瓣。

写进提示词时，背景用 `heavily blurred into a painterly bokeh` 压到主体之后。

### 2. 光

1 个有动机的主光 + 1 个轮廓光或环境光。

- 唯一光源：`sole light source`，如煤油灯、符火。
- 明暗对照：`dramatic chiaroscuro lighting`。
- 冷硬动作：`cold hard key light` 从侧上方打下，深阴影。
- 双色轮廓：`dual-tone rim light`。
- 黄金时刻：`golden-hour rim light`。
- 反差：冷蓝顶光打人物，暗黄环境光在背景。

写清方向、色温和明暗。不写“电影感”，写“光从哪来、照到哪、剩下哪里在阴影里”。

### 3. 材质

逐项映射，写物理行为：

| 原物 | 升级后 |
|---|---|
| 廉价化纤 | 重磅真丝、皇家丝绒、重工蕾丝、厚重绸缎 |
| 塑料盔甲 | 带战损划痕的锻钢、冰冷风化钢面 |
| 亮面塑料皮 | 哑光战术皮、湿感高定皮、镜面皮革 |
| 亮片布 | 珠光面料、半透明水晶纱 |
| 塑料道具 | 珐琅、银器、生锈铁 |
| 普通袜子 | 半透明薄纱、自然肤色透出、轻微勒痕 |
| 普通发丝 | 有光泽的绘画发束、丝滑流动发束 |

每个材质至少写一个物理后果：反光、受力、勒痕、褶皱、垂坠、透光、磨损。

### 4. 脸与发

保留身份与骨相，只做局部精修：

- 骨相：`slim V-shaped jawline`、`delicate high nose bridge`
- 皮肤：`flawless pale skin`、`velvety matte`、`natural skin texture`、`subsurface scattering`
- 眼睛：`glassy, watery catchlights`、`piercing red eyes with fiery catchlights`
- 神态：`cold, lethal gaze`、`resolute yet melancholic gaze`、`slightly hollow, doll-like gaze`
- 头发：`glossy painted clumps of strands`、`silky flowing strands`、`thick, glossy painted clumps`

### 5. 胶片与镜头

默认胶片包：

`vintage 35mm film photography, heavy film grain, noticeable halation, light leaks, heavy vignetting, desaturated color grading, chromatic aberration, ultra-sharp focus on facial features`

按需加：

- `extreme shallow depth of field`
- `creamy painterly bokeh`
- `anamorphic lens flare`
- `subtle motion blur`
- `volumetric dust`

---

## 五、反差与减法

### 反差设计

让 A 面（人物/服装）与 B 面（环境/色调）互相对抗：

- 光鲜梦幻的芭蕾裙 vs 阴森老宅与纸钱灰
- 圣洁修女 vs 漆黑教堂与生锈铁链
- 白日阳光下的僵尸 vs 传统志怪符纸
- 纯净蓝白服装被冷蓝追光打亮 vs 背景暗黄环境光

写进提示词时，两套光色分开写，不要混成一个颜色。

### 减法

用户说“太土”“太梦幻”“不要霓虹”时，删掉那类词，换成更克制、更物理的描述：

- 不要霓虹：`lit only by a single cold white key light, deep shadows, desaturated color palette`
- 不要太梦幻：`dim, overgrown magical greenhouse`、`faded and desaturated colors`、`moody side light`、`floating fireflies`
- 不要赛博：`matte tactical leather`、`wet concrete`、`rain`、`no colorful neon` 改成单一冷白光

### 做旧不是弄脏

- 旧的是胶片层：颗粒、漏光、暗角、褪色、色差。
- 皮肤和材质要干净：`flawless skin`、`clean and vivid`、`natural skin texture`。
- 避免把“脏、糊、油腻”写进可见材质。

---

## 六、迭代修改

用户说“神了，再设计这个”时：换图后重新读图三清单，沿用同一风格包，但不复制上一张的场景和道具。

用户说“这个太对味道了，但 X 要改”时：只改 X 相关的句子，保留主题、光、胶片包，避免把成功版本推翻。

用户说“修这个，人脸有点丑”时：降到 L1，只写骨相、皮相、眼妆、面部光，不要换背景和服装。

用户说“要基于原图、看得出原图”时：降到 L1/L2，关系句保留更多类别，Part 3 只写最小变更集。

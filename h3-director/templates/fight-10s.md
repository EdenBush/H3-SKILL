# 10 秒打斗单元模板：交锋账本 + 六镜

**用途**：写一个 10 秒的近身/兵器/术法打斗单元。先填四图，再排六镜，最后写成可直接粘贴的提示词；末尾过执行闸。

**如果用户要"拳拳到肉 / 痛感 / 高燃 / 特效大片 / 快节奏"**：用 `fight-pain-10s.md`（10 镜 + 六帧重击 + 双变形 + 损伤链 + 同拍双动 + 世界动态 + 逐镜审计），并把本模板的 B 图升级为"同拍双动表"。本模板的 6 镜是标准版，不是痛感版上限。

**不适用**：纯追逐、纯术法仪式（用 `vfx-10s.md`）、纯文戏对峙（用 `scene-10s.md`）。有术法对轰的打斗，本模板 + `vfx-10s.md` 的能量账本一起用。

---

## 1. 先填四图（内部，不交付）

### 1.1 S 图（沿用整场账本 + 本单元增量）

```text
【S 图 · 场景 __】
■ 定向：上=北（远墙），下=南（镜头侧），左=西，右=东。
■ 节点 N：门/窗/座椅/扶手/桌/柱……各在哪面墙、朝哪、能不能过人。
■ 锚区 P：人能站/坐的点；每个 P 同时只给一个人。
■ 机位点 K：高度 + 角度 + 焦段 + 前景 + 看向点；至少一个低于眼高 30cm，一个高于眼高 40cm，一个侧向，一个插入。
■ 通道/障碍/掩体：谁能走、谁被挡、谁有退路。
■ 高低面/可破坏物：地面/座椅/桌面/扶手/车厢连接处；破坏后留下什么。
■ 光：主光/辅光/色温/方向；画外空间；未覆盖的墙不假设。
■ 可站立面/可借力面/碎片方向/坠落方向（打斗专用四行）。
```

### 1.2 B 图：交锋账本

一行一次攻击。**缺接触点=没打中；缺受击反应=没重量；缺新位置=下一拍瞬移；缺环境/声音=没有证据。**

**动作场优先用"同拍双动"：** 每一拍两列都写 c1/c2 的主动作（一个发起、另一个同拍反应），不要一人出招一人等。表格见 `pain-fight.md` 第 2 节；本表只做接触细节的补充。

| # | 时间 | 攻击者 | 起手 | 路径 | 接触点（双方具体部位） | 受击反应 | 新位置 | 环境/声音 |
|---|---|---|---|---|---|---|---|---|
| A1 | 0.00-1.20s | c2 | 右手符带 | 沿扶手杆横向 | c2 符带面 ↔ c1 右肩外侧（擦过） | c1 右肩衣料裂开，上身向左闪 | c1 P2→P2 北侧；c2 原地 | 符带破空声；扶手杆震了一下 |
| A2 | 1.20-2.40s | c1 | 右拳拳面 | 从右肩前方沿向前斜线 | c1 右拳拳面 ↔ c2 符带面 | 符带压向 c2 胸口，c2 左脚后滑 20cm | c1 P2→P3 前缘；c2 P3→P3 后缘 | 拳面撞布面的闷响；鞋底擦地 |
| A3 | 2.40-3.60s | c1 | 右拳套放电 | 拳面前 10cm 的锥形 | c1 锥形 ↔ c2 符带面 | 符带撕开，带尾烧红；c2 后退两步 | c1 原地；c2 P3 后缘→P4 前缘 | 放电爆响；符带燃烧细响 |
| A4 | 4.80-7.20s | c1+c2 | 双方同时出手 | 两条轴相对 | c1 锥形 ↔ c2 扇面（交点） | 扇面被压回 0.4m；c2 右脚后滑；c1 右肩前顶 | c1 P3 前缘→P3 侧；c2 P4 前缘→P4 侧 | 交点白边炸开；车窗第一道裂纹 |
| A5 | 7.20-10.00s | c1 | 左肘尖 | 转身横撞 | c1 左肘尖 ↔ c2 右前臂内侧 | c2 右前臂被撞开，背撞后门 | c1 P3 侧；c2 P4 侧（背靠后门） | 后门框震动；符带短一截、带尾冒烟 |

### 1.3 E 图（有术法时）

```text
【E 图 · c1 拳套】
■ 源：右拳套背面三环；从右前臂纹路逐段亮到拳面；一次脉冲。
■ 形：三层同心环 + 前向锥形（宽 40cm，长 1.6m）；不是一团光。
■ 路：右前臂纹路 → 三环 → 拳面前 10cm 压缩点 → 锥形。
■ 蓄：三环逐格亮；全亮后 0.3s 内释放，不提前。
■ 轴：前向偏左 10°；镜头在轴左侧 40°。
■ 触：与 c2 扇面在 c1 身前 1.2m、胸口高度相接；锥形推进，扇面被压回。
■ 果：c2 后退两步、扇面裂开、带尾烧红；c1 右肩后坐、拳套裂缝；车窗裂纹、灯管闪。
■ 留：拳套裂缝、车窗裂纹、地面焦痕；下一单元继承。
■ 声：低频嗡鸣 → 短促爆响 → 交点撕裂 → 电流噼啪。

【E 图 · c2 符带】
■ 源：右手腕内侧蓝色纹路；持续供给。
■ 形：4cm 宽符带，可展开成 1.2m 扇面；带面有可读符文。
■ 路：手腕 → 掌心 → 带身 → 带尾；逐段亮。
■ 蓄：扇面展开前带身绷直；展开后 0.5s 内不释放。
■ 轴：前向偏右 15°；与 c1 锥形在交点相接。
■ 触：扇面接住锥形；交点白边炸开；扇面被压回 0.4m。
■ 果：c2 后退、右脚擦地、带尾烧红；扇面短暂熄灭后重新亮起。
■ 留：短一截的符带、带尾蓝烟、地面焦痕。
■ 声：带身抖开的“啪”声 → 扇面低鸣 → 交点撕裂 → 带尾燃烧细响。

【对轰交点】
■ 交点：c1 身前 1.2m、胸口高度、两人之间偏 c1 一侧。
■ 结算：c1 锥形推进 0.4m；c2 扇面被压回；交点白边炸开；c2 先退。
■ 镜头：K5 在轴左侧 40°，同时看到两条轴、交点、c1 右肩前顶、c2 右脚后滑。
```

### 1.4 C 图：六镜表

| 镜 | 时间 | K# / 高度 / 角度 | 焦段 / 景别 | 前景 | 覆盖 | 切因 | 必须看见 | 必须不看见 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.00-1.20s | K1 / 胸高 / 平视偏南 | 35mm / 中景（腰以上） | 扶手杆 | A1 起手 | 建立距离 | 两人站位、符带射出 | 接触结果 |
| 2 | 1.20-2.40s | K4 / 地板 0.3m / 低角 | 24mm / 中近景（胸口以上） | 座椅前缘 | A2 接触 | 尺度/力量 | 拳面撞符带、符带被压 | 两人全身 |
| 3 | 2.40-3.60s | K5 / 肩高 / 侧向 | 50mm / 近景（肩以上） | c1 右肩 | A3 放电 | 立场/后果 | 锥形喷出、c2 后退、带尾烧红 | c2 完整脸 |
| 4 | 3.60-4.80s | K3 / 高角 2.2m | 28mm / 中景（腰以上） | 扶手杆顶 | 呼吸+A4 起手 | 知识/空间 | 两人同时蓄力、扇面展开 | 接触结果 |
| 5 | 4.80-7.20s | K5 / 肩高 / 侧向 40° | 35mm / 中景（腰以上） | 交点白边 | 对轰交点 | 尺度/奇观 | 两条轴、交点、两人受力 | 完整全身 |
| 6 | 7.20-10.00s | K1 / 胸高 / 平视偏南 | 35mm / 中全景（七分身） | 后门 | A5 余波 | 收束 | 新位置、车窗裂纹、蓝烟 | 下一单元结果 |

**六镜职务**：关系 → 接触 → 受力/后果 → 呼吸/蓄力 → 对轰/奇观 → 收束。**不是"中景+特写+慢镜"三件套。**

**收束镜也要建立左右/前后**：写清 c1 在画面哪一侧、c2 在哪一侧、谁在前谁在后；不能只写"他站在 P3 侧"。**U2/U3 的收束镜不要都用同一个高角/同一景别**；至少换一次高度、景别或轴线侧。

**有台词时**：打斗单元只给一句，放在脸可见的静止镜里；台词前后写 `(S1)`/`(S2)` 或 `<Subject N> says:`，否则声音归属不稳。**7 镜有台词是脚本警告，不是硬失败**；人工确认每一刀有新信息、台词不跨切点、台词窗口镜头静止即可。

---

## 2. 提示词骨架（复制后替换方括号）

```text
[slot declarations]

integrated_multimodal_description:

CHARACTER: [style lock verbatim] [c1 identity + three markers] [c2 identity + three markers]

POSE AND STAGING:
World: [landmark sentence: door/window/seats/handrails, fixed order, light direction]
Slots: c1 stands at [P2], [facing east], [weight on front foot], [right gauntlet on right hand];
c2 stands at [P3], [facing west], [weight on left hip], [blue ribbon in right hand]; the distance
between them is [3.2 metres].
Shot: [K1 at the west end, south of the aisle; the handrail enters the near foreground; exactly
two people in the frame].

TIMELINE:
0.00-1.20s: [Shot 1] [c2's right hand snaps up; the ribbon shoots along the handrail; c1 ducks
left; the ribbon grazes his right shoulder and cuts the jacket; he plants his right foot.]
1.20-2.40s: At 00:01.200, the camera cuts to [Shot 2] [K4 on the floor, low angle, 24mm; c1 drives
forward; his right knuckles hit the flat of her ribbon; the ribbon folds against her chest; her
left heel slides back 20cm; the seat behind her dents.]
2.40-3.60s: At 00:02.400, the camera cuts to [Shot 3] [K5 side, 50mm; the three rings on his
gauntlet flare; a blue cone erupts from his knuckles; it tears the ribbon; the tail burns red;
she is thrown back two steps; his right shoulder recoils.]
3.60-4.80s: At 00:03.600, the camera cuts to [Shot 4] [K3 high angle, 28mm; she shakes the
burning tail; he shakes his right hand; they reset at 1.8m; the ceiling light flickers; she opens
the ribbon into a 1.2m fan; his three rings light up.]
4.80-6.00s: At 00:04.800, the camera cuts to [Shot 5] [K5 side 40°, 35mm; both attack; his cone
and her fan extend toward each other across the 1.8m gap; the air between them distorts.]
6.00-7.20s: The cone and the fan meet at a point 1.2m in front of his chest; the intersection
flares white; the fan is pushed back 0.4m; her right heel slides; his right shoulder drives
forward, his left foot lifts.
7.20-8.60s: At 00:07.200, the camera cuts to [Shot 6] [K1 west end, 35mm; he drives his left elbow
into her right forearm; her forearm is knocked aside; her back hits the rear door; the door frame
shudders.]
8.60-10.00s: The window behind her cracks from the lower corner; the ribbon is a hand shorter,
the tail smoking; he stands at P3 side, his gauntlet cracked; the frame holds completely still.

CAMERA: [camera policy: 35mm/50mm, chest height or lower, stays entirely on the south side of
the c1-c2 axis; each cut lands on an impact or a new distance; final shot holds still.]

PHYSIOLOGY PRIORITY: impact reaction > balance > breathing > pain. Each hit lands on one primary
body part; at most one large change lands inside any single second.

LIGHT AND ATMOSPHERE: [cold white 5600K fluorescent from the ceiling; tunnel lights sweep the
windows every 2.5s in cold blue; red emergency light at the rear door; dust in the air; the light
flickers once at 4.2s; the new crack in the window catches the light.]

CONSISTENCY LOCK: exactly two people in the frame from the first frame to the last; [c1's right
gauntlet stays on his right hand; c2's ribbon stays in her right hand, one continuous 4cm strip;
the handrail stays bent at its middle; the window crack stays on the north wall behind c2; the
final positions are c1 at P3 side and c2 at P4 side, her back against the rear door].

overall_soundscape: [low train rumble; fluorescent hum; the ribbon snaps; knuckles hit; the
gauntlet whines; the discharge cracks; the window cracks; the rear door frame shudders; the
ribbon tail sizzles; both breathe hard; a tunnel light passes with a low whoosh.]

non_diegetic_music: N/A
```

**填法**：方括号是必须替换的事实，不是可省略的占位；每个替换项都要能在 S/B/E/C 图上找到。**不要保留方括号交付。**

---

## 3. 填好的窄例（地铁车厢 U2）

```text
Image 1 supplies the subway car as a three-dimensional space only — the window wall, the two rows
of seats, the two vertical handrails and the rear door — and supplies zero of its camera height,
angle, lens or framing. Ignore its lighting, materials and rendering style. The camera position
for this shot comes entirely from the shot descriptions below.

integrated_multimodal_description:

CHARACTER: Semi-realistic 3DCG cinematic render in the style of FINAL FANTASY VII REMAKE:
sculpted three-dimensional characters, matte skin with realistic subsurface response, isolated
hair and cloth strands, physically based materials, cinematic volumetric lighting, restrained
teal-and-amber grade. <Subject 1> is the man from <Picture 1>: short black hair, a long dark-grey
coat with a high collar, a heavy kinetic gauntlet on his right hand with three concentric rings
on the back. <Subject 2> is the woman from <Picture 2>: long dark hair tied low, a fitted dark
blue jacket with silver cuff clasps, a four-centimetre-wide blue ribbon talisman coiled in her
right hand, its edge marked with small white runes.

POSE AND STAGING:
World: a subway car at night; N1 the front door at the west end, N2 the rear door at the east
end, N3 a row of six windows along the north wall, N4 two rows of seats along the south wall, N5
two vertical handrails near the centre line; the ceiling fluorescent light runs from west to
east.
Slots: c1 stands at P2, the west section of the aisle, facing east, his weight on his front foot,
his right gauntlet low at his side; c2 stands at P3, the east section, facing west, her weight on
her left hip, the blue ribbon coiled in her right hand; the distance between them is 3.2 metres.
Shot: the camera stands at K1, the west end of the aisle, slightly south of the centre line; a
handrail enters the near foreground; exactly two people in the frame.

TIMELINE:
0.00-1.20s: [Shot 1] c2's right hand snaps up; the blue ribbon uncoils and shoots along the
handrail toward c1's chest; c1 ducks left; the ribbon grazes his right shoulder and cuts a thin
line through the dark-grey coat; he plants his right foot at the north side of P2.
1.20-2.40s: At 00:01.200, the camera cuts to [Shot 2] a low angle from the floor at K4, 24mm;
c1 drives forward; his right knuckles hit the flat of her ribbon; the ribbon folds against her
chest; her left heel slides back twenty centimetres; the seat behind her dents under the impact.
2.40-3.60s: At 00:02.400, the camera cuts to [Shot 3] a side view from K5, 50mm; the three rings
on his gauntlet flare; a blue cone erupts from his knuckles; the cone tears the ribbon along its
edge; the tail burns red; c2 is thrown back two steps to the front edge of P4; c1's right
shoulder recoils and his left foot lifts off the floor.
3.60-4.80s: At 00:03.600, the camera cuts to [Shot 4] a high angle from K3 at 2.2 metres, 28mm;
c2 shakes the burning tail; c1 shakes his right hand; they reset at 1.8 metres; the ceiling light
flickers once; c2 opens the ribbon into a 1.2-metre blue fan; c1's three rings light up one after
another.
4.80-6.00s: At 00:04.800, the camera cuts to [Shot 5] a side view from K5, forty degrees off the
axis, 35mm; both attack; c1's cone drives forward and left; c2's fan drives forward and right;
the two effects extend toward each other across the gap; the air between them distorts.
6.00-7.20s: The cone and the fan meet at a point 1.2 metres in front of c1's chest; the
intersection flares white; the fan is pushed back 0.4 metres; c2's right heel slides across the
floor; c1's right shoulder drives forward and his left foot leaves the floor.
7.20-8.60s: At 00:07.200, the camera cuts to [Shot 6] a wider view from K1 at the west end, 35mm;
c1 drives his left elbow into c2's right forearm; her forearm is knocked aside; her back hits the
rear door; the door frame shudders.
8.60-10.00s: The window behind her cracks from the lower corner; the ribbon is a hand shorter,
the tail smoking; c1 stands at the side of P3, his gauntlet cracked; the frame holds completely
still.

CAMERA: 35mm and 50mm lenses, mostly at chest height or lower; the camera stays entirely on the
south side of the c1-c2 axis; every cut lands on an impact or a new distance; the final shot holds
completely still.

PHYSIOLOGY PRIORITY: impact reaction > balance > breathing > pain. Each hit lands on one primary
body part; at most one large change lands inside any single second.

LIGHT AND ATMOSPHERE: cold white 5600K fluorescent light from the ceiling; tunnel lights sweep
the windows every 2.5 seconds in cold blue; a red emergency light glows at the rear door; dust
hangs in the air; the ceiling light flickers once at 4.2 seconds; the new crack in the window
catches the light.

CONSISTENCY LOCK: exactly two people in the frame from the first frame to the last; c1's right
gauntlet stays on his right hand; c2's ribbon stays in her right hand as one continuous
four-centimetre strip; the middle handrail stays bent; the window crack stays on the north wall
behind c2; c1 ends at the side of P3 and c2 ends at P4 with her back against the rear door.

overall_soundscape: A low train rumble under a thin fluorescent hum; the ribbon snaps through the
air; knuckles hit the flat of the ribbon with a dull impact; the gauntlet whines as the rings
charge; the discharge cracks once; the window cracks with a short glass snap; the rear door frame
shudders; the ribbon tail sizzles; both breathe hard in the pause; a tunnel light passes with a
low whoosh.

non_diegetic_music: N/A
```

---

## 4. 写完怎么验

### 4.1 对账三遍

```text
图→词：A1-A5 每一行都有执行句？接触点/受击反应/新位置/环境声音都在？
词→图：提示词里每个位置/方向/接触/特效/伤口，图上都有出处？
单元→单元：上一单元结束 = 本单元起始；本单元结束 = 下一单元起始？
```

### 4.2 执行闸

```text
[ ] 空间 ≥4：P#、距离、击退方向、门窗裂纹都对得上；没有瞬移/穿模。
[ ] 打斗 ≥4：A1-A5 五拍齐全；接触证据至少三件；两个人距离/节奏/武器/战术至少三样不同。
[ ] 特效 ≥4（有术法）：拳套/符带七项齐全；对轰有交点/胜负/镜头侧；环境到 3 级。
[ ] 人物 ≥4：换装测试不通过（动作依赖武器/距离）。
[ ] 节奏 ≥4：试探→接触→放电→呼吸→对轰→收束；结束在新位置/新问题。
[ ] U2/U3 也有 0.3–0.8s 的呼吸/恢复拍；对轰不能把它挤掉。
[ ] 三个单元没有重复同一个主形/同一个收束机位；至少换一次主形结构或镜头高度。
[ ] 有台词时：说话人 ID 写了吗？台词镜静止、脸可见、不跨切点？7 镜有台词是警告，人工确认每一刀有新信息。
```

### 4.3 画面推演

从 0.00s 到 10.00s，逐秒问：谁在哪、什么碰到什么、什么效果在哪个位置、观众先看谁。**画面停住/人物模糊/打斗变成两张照片/特效变成壁纸/不知道看谁——回四图补一行，不要加形容词。**

---

## 5. 常见失败

| 症状 | 病因 | 修法 |
|---|---|---|
| 两个人隔空比划 | B 图没有接触点 | 每行写双方具体部位；接触镜放接触侧 |
| 打斗像跳舞 | 没有攻防，双方同时各打各的 | 每一拍定攻击者/防守者；受击后再反击 |
| 打斗很软 | 只有位移，没有形变/惯性/声音/环境 | 接触证据五件至少三件；受击部位先形变 |
| 越打越乱 | 交锋后没更新位置 | B 图每行写新位置；单元结束写交接 |
| 有光没魔法 | E 图缺源/形/路/轴/触/果/留 | 补七项；每单元一个可指认事件 |
| 对轰像两团光 | 两条轴平行/没有交点 | 两条轴给角度差；写交点；镜头放侧面 |
| 大招后场景完好 | 没有环境反应/残留 | 补 3–4 级环境反应；下一单元继承 |
| 镜头拍不到接触 | 机位在接触另一侧/轴线背后 | C 图写覆盖行/必须看见；接触镜放接触侧 |
| 30 秒三单元没升级 | 每单元重复同一种交锋 | U1 规则 / U2 对轰 / U3 底牌 |

---

## 6. 一句话

**先填交锋账本，再排六镜；每一下有接触点、受击反应、新位置，镜头在接触的一侧。** 六镜不是"中景+特写+慢镜"，是关系→接触→受力→呼吸→奇观→收束。

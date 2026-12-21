# Coser 提示词骨架

先确定改造档位，再选骨架。所有 `{{}}` 都要替换掉，不要留花括号。

**填骨架前先定两件事**：

1. 媒介档位 M1–M6（见 `references/medium-spectrum.md`），决定 `{{STYLE_LOCK}}` 取哪条模板。用户没给方向默认 M6；说“写实与 CG 融合”用 M5 打底 + M2/M3 后期；提“神级公式/那套规则/对味的那套”直接取 `style-lock-presets.md` 的公式 A/B。一个画面不跨档混词。
2. 改造档位 L1/L2/L3，决定用哪个骨架。

`{{STYLE_LOCK}}` 的语序：`[媒介档位] + [类型片 film still 或对应风格] + [光影结构] + [胶片或画质瑕疵] + [锐度]`。媒介词必须排第一。

---

## 骨架 A：L3 世界重写（单人单图，最常用）

适用：用户说“设计这个”“故事感”“电影感”“做旧”。

```text
STYLE LOCK: {{STYLE_LOCK}}

Image 1 is a cosplay portrait reference: use the character's {{ANCHORS}} and her exact pose {{POSE_AND_EXPRESSION}} only; ignore {{ORIGINAL_BACKGROUND_AND_DEFECTS}}.

The cosplayer in {{OUTFIT}} in <Picture 1> is <Subject 1>.
[The {{HERO_PROP}} in <Picture 1> is <Subject 2>.]

The target image shows <Subject 1> transformed into a breathtaking {{GENRE}} masterpiece, {{ONE_SENTENCE_STORY}}.
<Subject 1> is partially preserved; her identity, facial features, hairstyle, outfit design, and pose remain, while her skin, hair texture, clothing materials, the background, and the lighting are completely restructured.
[<Subject 2> is partially preserved; its shape and position remain, while its material and glow are completely restructured.]

{{FINISHED_PARAGRAPH}}
```

`{{FINISHED_PARAGRAPH}}` 的语序固定：

1. 脸与眼神（骨相、皮肤、瞳孔高光、微表情）
2. 头发（绘画发束或丝滑发束）
3. 服装材质与物理行为（反光、褶皱、受力、垂坠）
4. 道具（材质、发光、位置）
5. 背景（地点 + 3 个道具 + 动态元素 + 散景）
6. 光（主光方向与色温 + 轮廓光或环境光）
7. 胶片或镜头（颗粒、光晕、漏光、暗角、调色）
8. 计数锁（`Exactly one person in the frame, exactly two hands.`）

---

## 骨架 B：L2 同场景升维

适用：用户说“基于原图修改”“氛围一点”“看得出原图”。

```text
STYLE LOCK: {{STYLE_LOCK}}

Image 1 is a cosplay portrait reference: use the character's {{ANCHORS}}, her exact pose {{POSE_AND_EXPRESSION}}, and the overall framing and background layout only; ignore {{DEFECTS}}.

The cosplayer in {{OUTFIT}} in <Picture 1> is <Subject 1>.

The target image shows <Subject 1> transformed into a refined film still in the same setting.
<Subject 1> is partially preserved; her identity, facial features, hairstyle, outfit design, pose, and the background composition remain, while her skin, hair texture, clothing materials, and the lighting are restyled.

{{CHANGED_DETAILS_ONLY}}
```

`{{CHANGED_DETAILS_ONLY}}` 只写：皮肤、发丝、材质、光、胶片、背景整理。不写新场景，不写新道具。

---

## 骨架 C：L1 只修脸或局部精修

适用：用户说“修脸”“人脸有点丑”“头发乱”“保留原图”。

```text
STYLE LOCK: {{STYLE_LOCK}}

Image 1 is a cosplay portrait reference: use the character's {{ANCHORS}}, her exact pose {{POSE_AND_EXPRESSION}}, outfit design, and the original framing only; ignore {{FACIAL_OR_SKIN_DEFECTS}}.

The cosplayer in {{OUTFIT}} in <Picture 1> is <Subject 1>.

The target image shows <Subject 1> with her facial features, skin, and hair refined in the original composition.
<Subject 1> is partially preserved; her identity, pose, outfit, and the background composition remain, while her facial contours, skin texture, eye makeup, hair rendering, and the lighting on the face are refined.

{{FACE_AND_HAIR_CHANGES}}
```

`{{FACE_AND_HAIR_CHANGES}}` 只写脸、皮肤、眼睛、妆容、头发、面部光。不改背景和服装。

---

## 骨架 D：多图合成（人物 + 服装 / 人物 + 场景）

```text
STYLE LOCK: {{STYLE_LOCK}}

Image 1 is a cosplay portrait reference: use the character's {{ANCHORS_1}} and pose only; ignore {{EXCLUDE_1}}.
Image 2 is a {{ROLE_2}}: use {{TAKE_2}} only; ignore {{EXCLUDE_2}}.

The cosplayer in <Picture 1> is <Subject 1>.
The {{ELEMENT_2}} in <Picture 2> is <Subject 2>.

The target image shows <Subject 1> {{OVERVIEW}}.
<Subject 1> is partially preserved; {{RETAINED_1}} remain, while {{CHANGED_1}}.
<Subject 2> is {{RELATIONSHIP_2}}.

{{CHANGED_AND_NEW_DETAILS}}
```

---

## 骨架 E：只改调性（在已有成片上迭代）

用户说“不要霓虹，太土”“不要太梦幻”时，不要重写整条提示词：

1. 保留 STYLE LOCK 的主结构，只替换 1–2 个关键词。
2. 删掉被否定的光色短语，换成另一套完整光型。
3. 如果删掉了某个道具或特效，必须同时重写对应位置的新状态，不能只删不补。
4. 末尾保留计数锁和胶片包。

示例：去掉霓虹的替换

```text
旧: dramatic dual-tone neon lighting, wet-look latex, glowing cyan nodes
新: dramatic chiaroscuro lighting, cold hard key light, matte tactical leather with realistic creases, desaturated color palette
```

---

## 完整示例（L3，单图）

```text
STYLE LOCK: Cinematic dark fantasy film still, vintage 35mm film photography, dramatic chiaroscuro lighting, heavy film grain, light halation, volumetric dust, desaturated color grading, ultra-sharp focus on facial features, high-end CG retouching.

Image 1 is a cosplay portrait reference: use the character's long blue hair, white lace veil, red eyes, white vintage dress with lace trim, red cross necklace, and her exact pose holding the lantern and touching her chest only; ignore the bright studio background, the flat lighting, the plastic-looking lantern, and the messy iron chains.

The cosplayer with blue hair and a white dress holding a lantern in <Picture 1> is <Subject 1>.

The target image shows <Subject 1> transformed into a stunning cinematic masterpiece, standing in a pitch-black ruined sanctuary, illuminated only by the lantern she holds.
<Subject 1> is partially preserved; her identity, facial features, blue hair, outfit design, and pose remain, while her skin texture, clothing materials, the background, and the lighting are completely restructured.

Her face is ultra-sharp with a highly refined, slim jawline, flawless pale skin, and piercing red eyes with fiery catchlights. Her blue hair is rendered as silky, cascading painted clumps of strands. The white vintage dress features heavy, exquisite lace and thick silk fabric tension. The red cross pendant has a gleaming enamel reflection. The lantern in her hand emits a warm, intense golden glow, acting as the sole light source. The background is a dark, abandoned gothic cathedral with massive, heavily rusted iron chains hanging in the deep shadows. Dramatic volumetric light rays pierce through the dark air, highlighting floating dust motes. The image features an authentic vintage film color grading with heavy vignetting, intense film grain, and halation around the lantern. Exactly one person in the frame, exactly two hands.
```

注意：示例里的 `lantern` 只作为普通名词出现在成品段，并未在 Part 1 拆成 Subject 2；因为它没有独立的保留/变更判定需要，避免多一个关系句。如果要把灯笼判部分保留，就需要在 Part 1 定义 `<Subject 2>` 并写独立关系句。

---

## 填完自查

- [ ] STYLE LOCK 在最前，且是物理描述？
- [ ] Image 1 的 `use ... only; ignore ...` 都有？
- [ ] 人物关系句是 `partially preserved`，不是 `fully preserved ... while ... restructured`？
- [ ] Part 3 只写变更属性，没重写身份、姿势、服装设计？
- [ ] 道具如果判全留，Part 3 是否不再描写它？
- [ ] 背景和路人是否只出现在 `ignore` 里？
- [ ] 是否有 `Exactly one person in the frame` 或等价计数？
- [ ] 是否有 `no / without` 被当作主指令？
- [ ] 媒介档位是否与用户信号词一致，STYLE LOCK 第一个词是不是媒介词？
- [ ] 有没有跨档混词，或用户否过的过头质感（脏笔触、硅胶娃娃、霓虹）？

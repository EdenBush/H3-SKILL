#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""美工资产提示词离线自检。

纯标准库：不联网、不调用任何平台、不读任何密钥。只做文本检查。

用法：
  python scripts/check_asset_prompt.py --dialect oldx [--role character|scene|showcase|prop|ensemble]
                                       [--target a1|a2] [--json] [文件|-]
  python scripts/check_asset_prompt.py --dialect en    [--role identity|environment|prop|showcase]
                                       [--style-lock "一段原文"] [--json] [文件|-]
  python scripts/check_asset_prompt.py --dialect edit  [--json] [文件|-]
  python scripts/check_asset_prompt.py --dialect slots [--json] [文件|-]
  python scripts/check_asset_prompt.py --selftest

退出码：有 error 时为 1，否则为 0（warn / info 不算失败）。
规则出处见 references/ 下的对应文件；本脚本只做机械检查，不替代人工自检。
"""
import argparse
import json
import re
import sys

# --------------------------------------------------------------------------
# 词表
# --------------------------------------------------------------------------

# 方言 A：来自 oldx-3d 的校验词表（common.py），原样保留
CLOUD_BUILTIN_PREFIX = ("UE5渲染的3D动漫CG风格，采用极繁主义设计，构图冲击力强。"
                        "画面细节丰富，具备富有张力的构图美感。")
REDUNDANT_PREFIX_TERMS = ("UE5渲染", "3D动漫CG", "极繁主义", "构图冲击力强", "画面细节丰富", "构图美感")
HOLLOW_QUALITY_TERMS = ("8K", "4K", "超高清", "大师作品", "杰作", "极致细节", "绝美光影",
                        "电影级画质", "高清渲染", "非常精致", "顶级画质", "大片质感")
STYLE_OR_CAMERA_TERMS = ("索尼", "佳能", "尼康", "富士", "徕卡", "莱卡", "ARRI", "RED相机",
                         "油画风", "水彩风", "插画风", "动漫风", "3D渲染风格", "写实照片风格")
NEGATIVE_PHRASES = ("没有雀斑", "不要剑鞘", "无杂物", "不要出现", "没有多余", "不要有")
CHARACTER_CARTOON_TERMS = ("大杏眼", "大眼", "圆眼", "鹅蛋脸", "可爱", "萌", "幼态")
CHARACTER_LAYOUT_ANCHORS = ("4:6", "40%", "60%")
CHARACTER_FOOTWEAR_ANCHORS = ("靴", "履", "鞋", "足")
SCENE_REQUIRED_ANCHORS = ("广角", "大景深")
SCENE_FORBIDDEN_DOF_TERMS = ("浅景深", "背景虚化", "焦外", "散景", "移轴", "微缩", "沙盘", "微距")
SCENE_MMO_SLOP_TERMS = ("荧光绿", "发光法阵", "炫光特效")
PROP_FORBIDDEN_SPLIT_TERMS = ("分屏", "上半区", "下半区", "四视图", "三视图",
                              "放大特写", "局部特写", "多角度拼图")
PROP_BACKGROUND_ANCHORS = ("纯色背景", "纯色底", "纯灰底", "纯黑底", "棚拍底", "棚拍背景")
PROMPT_MAX_CHARS = 400

# 方言 A：资产阶段新增（oldx 词表里没有，但资产角色必须管）
NEGATIVE_PERSON_TERMS = ("没有人", "不要人", "无人物", "没有人物", "不要出现人")
NEGATIVE_TEXT_TERMS = ("无文字", "没有文字", "不要文字", "无字")
POSITIVE_PERSON_ANCHORS = ("零人物", "空镜", "空无一人")
LONG_GARMENT_TERMS = ("裙", "风衣", "袍", "长衫", "大衣")
ENV_DRAMATIC_LIGHT_TERMS = ("体积光幕", "暗底", "色光配方")

# 方言 B
EN_HOLLOW_TERMS = ("beautiful", "stunning", "gorgeous", "cinematic", "dramatic", "atmospheric",
                   "moody", "elegant", "realistic", "photorealistic", "high quality",
                   "masterpiece", "best quality", "8k", "ultra detailed", "highly detailed",
                   "intricate", "epic", "breathtaking")
EN_NEGATIVE_RE = re.compile(r"\b(no|without|not|never|none)\b", re.IGNORECASE)
EN_SHOT_SIZE_RE = re.compile(r"\b(three-quarter shot|medium shot|close-up|full-body shot|"
                             r"wide shot|long shot|medium close-up)\b", re.IGNORECASE)
EN_COUNT_LOCKS = ("exactly one", "zero human figures", "zero people", "zero animals")

# 三档首镜锚 + 两条短版风格锁（与 references/04-dialect-en-five-part.md 第二节逐字一致）
EN_STYLE_LOCKS = (
    "Fully computer-generated character animation with the sculpted, stylized character design and refined CG "
    "finish of FINAL FANTASY VII REMAKE. Preserve the supplied design, age and complexion, with restrained cheek "
    "color, coherent sculpted facial volumes through speech and expression, fine controlled skin texture, layered "
    "hair clumps and distinct cloth, leather and metal surfaces. The entire image remains an authored 3D animated "
    "world, with no live-action face substitution.",
    "Stylized in-game 3D cel-shaded character model animation with a high-fidelity anime action RPG aesthetic. "
    "The character is a dimensional 3D-modeled figure with solid volumetric perspective, clean SDF 2-tone "
    "cel-shaded facial lighting with soft ramp transitions, smooth poreless anime skin with restrained cheek color, "
    "sculpted 3D hair clumps with a crisp cel-shaded specular highlight band, fine variable-width colored outlines, "
    "crisp rim lighting, and hybrid stylized-PBR materials that sharply distinguish metallic trims, sleek leather "
    "and structured 3D cloth folds. The entire shot maintains the in-game 3D cel-shaded model identity, distinct "
    "from both flat 2D illustration and semi-realistic 3DCG.",
    "Shot on 35mm Kodak Vision3 film with an ARRI Alexa 65 camera and Cooke S4 prime lenses, adopting a heavily "
    "desaturated, low-saturation cinema color grade, muted slate-grey and pale dusty-amber tones, soft low-contrast "
    "diffused lighting, smooth logarithmic highlight roll-off, lifted milky shadows, and fine organic 35mm film "
    "grain. Every person on screen maintains a natural matte skin finish with zero oily sheen or plastic glare, "
    "youthful supple cheek volume, and a completely smooth, flat nasolabial transition beside the nose and mouth "
    "with zero nasolabial folds, zero marionette lines, and zero forehead creases even during crying and speech.",
    "Photorealistic cinematic film still, live-action film look, natural skin texture with visible pores, fine "
    "vellus hair and real subsurface scattering, subtle lens vignette, restrained teal-and-slate color grade.",
    "2.5D semi-realistic anime render, cel-shaded volumetric lighting, soft painterly skin shading, glossy detailed "
    "eyes with layered iris highlights, crisp high-frequency fabric detail, cinematic shallow depth of field.",
)
# 风格锁原文里自带的否定分句：逐字锚，不算违规
EN_LOCK_NEGATIVE_ALLOWLIST = ("no live-action face substitution",)

# 方言 C
EDIT_FUZZY_REFS = ("the reference images", "the previous images", "all inputs",
                   "these pictures", "the two images", "the images")
EDIT_STRUCTURE_LEAKS = (r"Define <Subject", r"Let Subject \d+ be", r"Section \d", r"Identify ")
EDIT_TEXT_PLACEHOLDERS = (r"etc\.", r"\ba line of text\b", r"\bsome text\b", r"\ba title\b",
                          r"\ba slogan\b", r"一段文字", r"若干行")
EDIT_ANCHOR_WORDS = {
    "beside", "at", "in", "on", "under", "behind", "near", "between", "against", "across",
    "along", "toward", "towards", "from", "to", "and", "or", "as", "while", "where", "which",
    "that", "stands", "sits", "holds", "wears", "remains", "stays", "is", "has", "does",
    "casts", "emits", "performs", "keeps", "appears", "occupies", "fills", "faces", "leans",
}

# 槽位交接
RETENTION_ENUM = ("fully_preserved", "partially_preserved", "attribute_transfer",
                  "weak_reference", "strictly_avoided")
KNOWN_SHELL_KEYS = ("subject_definitions", "summary", "retention_analysis",
                    "detailed_description", "overall_soundscape", "non_diegetic_music",
                    "integrated_multimodal_description")

LEVEL_ORDER = {"error": 0, "warn": 1, "info": 2}


# --------------------------------------------------------------------------
# 基础工具
# --------------------------------------------------------------------------

def finding(level, code, msg):
    return {"level": level, "code": code, "msg": msg}


def count_chars(text):
    """非空白字数（与 oldx prompt_stats 一致）。"""
    return sum(1 for ch in text if not ch.isspace())


def strip_first_cn_sentence(text):
    """A2 目标端：把第一句风格锁切掉，返回 (风格锁, 正文)。"""
    for i, ch in enumerate(text):
        if ch in "。！？":
            return text[: i + 1], text[i + 1:]
    return "", text


def strip_first_en_sentence(text):
    m = re.search(r"\.\s+", text)
    if not m:
        return "", text
    return text[: m.start() + 1], text[m.end():]


def strip_known_style_lock(text):
    """如果正文以三档首镜锚 / 短版风格锁开头，把它整段切掉。返回 (风格锁, 正文, 是否命中)。"""
    for lock in EN_STYLE_LOCKS:
        pattern = r"\s+".join(re.escape(part) for part in lock.split())
        m = re.match(pattern, text, re.IGNORECASE)
        if m:
            return text[: m.end()], text[m.end():].strip(), True
    return "", text, False


def find_terms(text, terms, lower=False):
    t = text.lower() if lower else text
    return [term for term in terms if (term.lower() if lower else term) in t]


# --------------------------------------------------------------------------
# 方言 A：3D CG 高密中文 TAG
# --------------------------------------------------------------------------

def check_oldx(text, role=None, target="a1"):
    f = []
    t = text.strip()
    lock, body = ("", t)
    if target == "a2":
        lock, body = strip_first_cn_sentence(t)
        if not lock:
            f.append(finding("warn", "oldx.a2_no_lock",
                             "A2 目标端需要自备风格锁一句；正文里没找到以句号结尾的第一句"))
        else:
            f.append(finding("info", "oldx.a2_lock", "已把第一句当风格锁处理：%s" % lock[:40]))

    chars = count_chars(body)
    limit = PROMPT_MAX_CHARS
    if role == "ensemble":
        f.append(finding("info", "oldx.ensemble_no_limit",
                         "群像长版不设 400 字上限（当前 %d 字）" % chars))
    elif chars > limit:
        f.append(finding("error", "oldx.over_limit",
                         "正文 %d 字，超过 %d 字上限；先删重复与水词，不删结构与材质" % (chars, limit)))
    else:
        f.append(finding("info", "oldx.chars", "正文 %d / %d 字" % (chars, limit)))

    redundant = find_terms(body, REDUNDANT_PREFIX_TERMS)
    if redundant:
        f.append(finding("error", "oldx.redundant",
                         "正文重复了云端前缀词（%s），会被判冗余" % "、".join(redundant)))
    hollow = find_terms(body, HOLLOW_QUALITY_TERMS)
    if hollow:
        f.append(finding("warn", "oldx.hollow",
                         "空泛水词（%s）不构成约束，占字数预算" % "、".join(hollow)))
    style_cam = find_terms(body, STYLE_OR_CAMERA_TERMS)
    if style_cam:
        f.append(finding("error", "oldx.style_or_camera",
                         "正文出现画风 / 器材词（%s），会拉偏渲染" % "、".join(style_cam)))
    neg = find_terms(body, NEGATIVE_PHRASES)
    if neg:
        f.append(finding("error", "oldx.negative",
                         "否定祈使（%s）没有负向分支，可能被正向采样" % "、".join(neg)))
    neg_person = find_terms(body, NEGATIVE_PERSON_TERMS)
    if neg_person:
        f.append(finding("error", "oldx.negative_person",
                         "「%s」是否定式；改写为「空镜，画面内零人物」" % "、".join(neg_person)))
    neg_text = find_terms(body, NEGATIVE_TEXT_TERMS)
    if neg_text:
        f.append(finding("warn", "oldx.negative_text",
                         "「%s」是否定式；改写为只写存在的纹样（表面只有云雷暗纹）" % "、".join(neg_text)))

    if role is None:
        f.append(finding("info", "oldx.no_role",
                         "未指定 --role，跳过模板专属检查（character/scene/showcase/prop/ensemble）"))
        return f

    if role == "character":
        cartoon = find_terms(body, CHARACTER_CARTOON_TERMS)
        if cartoon:
            level = "error" if target == "a1" else "warn"
            f.append(finding(level, "oldx.cartoon",
                             "易触发卡通化的词（%s），叠在云端 3D动漫CG 前缀上会秒变卡通脸"
                             % "、".join(cartoon)))
        if "四视图" in body:
            missing = [kw for kw in CHARACTER_LAYOUT_ANCHORS if kw not in body]
            if missing:
                f.append(finding("error", "oldx.layout",
                                 "四视图缺 4:6 版式锚（%s），上方特写占比易偏小" % "、".join(missing)))
        if any(kw in body for kw in LONG_GARMENT_TERMS) and not any(
                kw in body for kw in CHARACTER_FOOTWEAR_ANCHORS):
            f.append(finding("warn", "oldx.footwear",
                             "长衣 / 裙装未写鞋靴锚（靴/履/鞋/足），下方全身易裁成七分身"))
        if "画面仅一人" not in body:
            if "四视图" in body and "四视角容貌服饰一致" in body:
                f.append(finding("info", "oldx.one_person_equivalent",
                                 "四视图用「四视角容貌服饰一致」等价替代了「画面仅一人」"))
            else:
                f.append(finding("warn", "oldx.one_person", "角色资产缺数量锁「画面仅一人」"))
        if "立姿" not in body and "站姿" not in body:
            f.append(finding("warn", "oldx.standing", "身份卡缺「立姿 / 站姿」，姿势会被下游偷渡"))
        if "棚拍" not in body:
            f.append(finding("warn", "oldx.studio", "身份卡缺「棚拍」中性光与纯色底"))
    elif role in ("scene", "showcase"):
        missing = [kw for kw in SCENE_REQUIRED_ANCHORS if kw not in body]
        level = "error" if role == "scene" else "warn"
        if missing:
            f.append(finding(level, "oldx.scene_camera",
                             "缺必带镜头词（%s），远景易糊或视野过窄" % "、".join(missing)))
        dof = find_terms(body, SCENE_FORBIDDEN_DOF_TERMS)
        if dof:
            f.append(finding("error", "oldx.scene_dof",
                             "浅景深 / 微缩触发词（%s），易拍成虚焦或微缩玩具" % "、".join(dof)))
        mmo = find_terms(body, SCENE_MMO_SLOP_TERMS)
        if mmo:
            f.append(finding("warn", "oldx.scene_mmo",
                             "廉价网游荧光词（%s），改用丝缕冷雾 / 破云光柱等物理光效" % "、".join(mmo)))
        if role == "scene":
            if not any(kw in body for kw in POSITIVE_PERSON_ANCHORS):
                f.append(finding("error", "oldx.scene_zero_people",
                                 "环境卡必须写正向零人物锚（空镜，画面内零人物）"))
            body_wo = body
            for anchor in POSITIVE_PERSON_ANCHORS:
                body_wo = body_wo.replace(anchor, "")
            if any(kw in body_wo for kw in ("微渺", "背影", "人物")):
                f.append(finding("error", "oldx.scene_has_people",
                                 "环境卡必须零人物；尺度靠门 / 窗 / 桌椅 / 台阶的相对高度"))
            dramatic = find_terms(body, ENV_DRAMATIC_LIGHT_TERMS)
            if dramatic:
                f.append(finding("warn", "oldx.scene_light",
                                 "环境卡用了戏剧光词（%s），它的光会变成每一镜的光" % "、".join(dramatic)))
    elif role == "prop":
        split = find_terms(body, PROP_FORBIDDEN_SPLIT_TERMS)
        if split:
            f.append(finding("error", "oldx.prop_split",
                             "道具要求单一完整展示，删去分屏 / 特写 / 拼图词（%s）" % "、".join(split)))
        if not any(kw in body for kw in PROP_BACKGROUND_ANCHORS):
            f.append(finding("error", "oldx.prop_background",
                             "缺纯色背景锚（如 纯净深炭灰纯色背景），易混入杂乱场景"))
        if any(kw in body for kw in ("握持", "手持", "握着", "手握")):
            f.append(finding("warn", "oldx.prop_hand",
                             "道具卡不带握持；握法写进交付文字，或另做握持参考"))
    elif role == "ensemble":
        if "画面仅一人" in body:
            f.append(finding("error", "oldx.ensemble_one_person",
                             "群像不能写「画面仅一人」；写清人数与每人站位"))
    return f


# --------------------------------------------------------------------------
# 方言 B：英文五段式
# --------------------------------------------------------------------------

def check_en(text, role=None, style_lock=None):
    f = []
    t = text.strip()
    if style_lock:
        if not t.startswith(style_lock.strip()):
            f.append(finding("error", "en.style_lock_mismatch",
                             "第一句不是给定的风格锁原文；风格锁必须逐字复用"))
            body = t
        else:
            f.append(finding("info", "en.style_lock", "风格锁逐字匹配"))
            body = t[len(style_lock.strip()):].strip()
    else:
        lock, body, hit = strip_known_style_lock(t)
        if hit:
            f.append(finding("info", "en.style_lock_known",
                             "识别到内置风格锁原文（逐字匹配）：%s…" % lock[:40]))
        else:
            lock, body = strip_first_en_sentence(t)
            if lock:
                f.append(finding("info", "en.style_lock_assumed",
                                 "未给 --style-lock，第一句按风格锁处理并跳过水词检查：%s" % lock[:50]))
            else:
                f.append(finding("warn", "en.no_style_lock",
                                 "没找到以句点结尾的第一句；风格锁必须是第一句"))

    for phrase in EN_LOCK_NEGATIVE_ALLOWLIST:
        body = body.replace(phrase, "")

    hollow = [term for term in EN_HOLLOW_TERMS
              if re.search(r"\b%s\b" % re.escape(term), body, re.IGNORECASE)]
    if hollow:
        f.append(finding("warn", "en.hollow", "空泛词（%s）不构成约束" % ", ".join(hollow)))

    negs = EN_NEGATIVE_RE.findall(body)
    if negs:
        f.append(finding("warn", "en.negative",
                         "否定式 %d 处（%s）；改成 zero / exactly / 正向确定状态"
                         % (len(negs), ", ".join(sorted(set(n.lower() for n in negs))))))

    if not re.search(r"\d+\s*mm", body, re.IGNORECASE):
        f.append(finding("warn", "en.focal", "相机没写等效焦段（例：85mm equivalent lens）"))
    if EN_SHOT_SIZE_RE.search(body) and not any(
            k in body.lower() for k in ("framed from", "covering")):
        f.append(finding("warn", "en.framing",
                         "只写了景别名词；补裁切边界（framed from ... to ...）"))
    if not any(lock_word in body.lower() for lock_word in EN_COUNT_LOCKS):
        f.append(finding("warn", "en.count_lock",
                         "缺数量锁（exactly one figure / zero human figures）"))
    if re.search(r"\breading\b(?![^\"']{0,40}[\"'])", body):
        f.append(finding("warn", "en.text_quotes",
                         "reading 后面没跟引号；画面内文字必须逐字加英文双引号"))

    if role is None:
        f.append(finding("info", "en.no_role",
                         "未指定 --role，跳过资产角色检查（identity/environment/prop/showcase）"))
        return f

    low = body.lower()
    if role == "identity":
        if "exactly one figure" not in low:
            f.append(finding("error", "en.identity_count", "身份卡缺 exactly one figure"))
        if "standing" not in low:
            f.append(finding("error", "en.identity_standing", "身份卡缺 standing upright（立姿）"))
        if not any(k in low for k in ("studio backdrop", "seamless", "plain dark charcoal")):
            f.append(finding("error", "en.identity_backdrop", "身份卡缺纯色棚拍底"))
        if "neutral expression" not in low:
            f.append(finding("warn", "en.identity_expression", "身份卡缺 neutral expression"))
    elif role == "environment":
        if "zero human figures" not in low:
            f.append(finding("error", "en.env_zero_people", "环境卡缺 zero human figures"))
        if "deep depth of field" not in low:
            f.append(finding("warn", "en.env_dof", "环境卡缺 deep depth of field"))
        if "wide" not in low:
            f.append(finding("warn", "en.env_wide", "环境卡缺 wide shot / 广角"))
    elif role == "prop":
        if "exactly one" not in low:
            f.append(finding("error", "en.prop_count", "道具卡缺 exactly one"))
        if not any(k in low for k in ("seamless", "plain dark charcoal", "plain black")):
            f.append(finding("error", "en.prop_backdrop", "道具卡缺纯色棚拍底"))
        if "margin" not in low:
            f.append(finding("warn", "en.prop_margin", "道具卡缺四边留白（empty margin on all four sides）"))
    return f


# --------------------------------------------------------------------------
# 方言 C：H3 图片编辑三段式
# --------------------------------------------------------------------------

def split_sentences(text):
    return [s.strip() for s in re.split(r"(?<=\.)\s+", text.strip()) if s.strip()]


def check_edit(text):
    f = []
    t = text.strip()
    if "\n" in t:
        f.append(finding("error", "edit.newline", "提示词必须是一整段，不能有换行 / 小标题 / 项目符号"))
    for pat in EDIT_STRUCTURE_LEAKS:
        if re.search(pat, t):
            f.append(finding("error", "edit.structure_leak", "出现结构指令（%s），编辑模型会照做" % pat))
    for ref in EDIT_FUZZY_REFS:
        if ref in t.lower():
            f.append(finding("error", "edit.fuzzy_ref", "模糊指代「%s」；必须逐张写 <Picture N>" % ref))
    if "The target image" not in t:
        f.append(finding("error", "edit.no_target", "Part 2 缺固定开头 The target image"))

    # 定义：in <Picture N>[ and <Picture M>] is <Subject K>.
    defs = list(re.finditer(r"in (<Picture \d+>(?: and <Picture \d+>)*) is <Subject (\d+)>\.", t))
    defined = {}
    for m in defs:
        defined[m.group(2)] = m.start()
    if not defined:
        f.append(finding("error", "edit.no_definitions", "Part 1 没有定义任何 <Subject N>"))
    for m in re.finditer(r"<Subject (\d+)>", t):
        n = m.group(1)
        if n not in defined:
            f.append(finding("error", "edit.undefined_subject", "<Subject %s> 没有在 Part 1 定义" % n))
        elif m.start() < defined[n]:
            f.append(finding("error", "edit.use_before_define", "<Subject %s> 先使用后定义" % n))

    # 关系句：每个 Subject 恰好一句
    sentences = split_sentences(t)
    rel_count = {n: 0 for n in defined}
    rel_index = {}
    fully_marked = set()
    for i, s in enumerate(sentences):
        for n in defined:
            tok = "<Subject %s>" % n
            if tok not in s:
                continue
            if re.search(re.escape(tok) + r" is fully preserved(?=[.,;]|$)", s):
                rel_count[n] += 1
                rel_index[n] = i
                fully_marked.add(n)
                if s.strip() != "%s is fully preserved." % tok:
                    f.append(finding("error", "edit.full_preserved_dirty",
                                     "完全保留句必须干净独立：%s" % s[:80]))
            elif re.search(re.escape(tok) + r" is partially preserved", s):
                rel_count[n] += 1
                rel_index[n] = i
            elif re.search(re.escape(tok) + r" (supplies|serves as a weak)", s):
                rel_count[n] += 1
                rel_index[n] = i
    for n, c in rel_count.items():
        if c == 0:
            f.append(finding("error", "edit.no_relationship", "<Subject %s> 没有关系声明句" % n))
        elif c > 1:
            f.append(finding("error", "edit.multi_relationship",
                             "<Subject %s> 有 %d 句关系声明；每个 Subject 恰好一句" % (n, c)))

    # 完全保留后不得再描写（启发式）
    for n, idx in rel_index.items():
        tok = "<Subject %s>" % n
        if n not in fully_marked:
            continue
        for s in sentences[idx + 1:]:
            m = re.search(re.escape(tok) + r"\s*([A-Za-z]+)", s)
            if m and m.group(1).lower() not in EDIT_ANCHOR_WORDS:
                f.append(finding("warn", "edit.redescribe",
                                 "完全保留的 <Subject %s> 后面挂了形容词「%s」；它只能作裸锚点"
                                 % (n, m.group(1))))

    for pat in EDIT_TEXT_PLACEHOLDERS:
        if re.search(pat, t, re.IGNORECASE):
            f.append(finding("warn", "edit.text_placeholder", "文字 / 数据必须逐字写全（命中 %s）" % pat))
    if '"' in t:
        f.append(finding("warn", "edit.double_quote", "画面内文字用单引号，不要用 ASCII 双引号"))
    negs = EN_NEGATIVE_RE.findall(t)
    if negs:
        f.append(finding("warn", "edit.negative",
                         "否定式 %d 处；改成可见的确定状态" % len(negs)))
    if re.search(r"^\s*\d+:\d+\s*$", text, re.MULTILINE):
        f.append(finding("info", "edit.aspect_ratio", "检测到画幅行（W:H 最简整数比）"))
    if "adaptive" in t.lower():
        f.append(finding("error", "edit.adaptive", "画幅永不输出 adaptive"))
    return f


# --------------------------------------------------------------------------
# 槽位交接
# --------------------------------------------------------------------------

def check_slots(text):
    f = []
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    decls = {}
    for ln in lines:
        if not re.match(r"^Image \d+", ln):
            continue
        nums = re.findall(r"Image (\d+)", ln)
        for n in nums:
            decls.setdefault(int(n), ln)

    if not decls:
        f.append(finding("error", "slots.no_declarations", "没找到以 Image N 开头的声明句"))
    else:
        top = max(decls)
        gaps = [n for n in range(1, top + 1) if n not in decls]
        if gaps:
            f.append(finding("error", "slots.gap", "槽位编号不连续，缺 Image %s" % gaps))
        for n, ln in sorted(decls.items()):
            low = ln.lower()
            if not any(k in low for k in ("ignore", "copy zero", "is unused", "only",
                                          "three-dimensional space",
                                          "camera position for this shot comes entirely from")):
                f.append(finding("warn", "slots.no_exclude",
                                 "Image %d 的声明句没有写排除项（ignore / copy zero / only）" % n))
            if any(k in low for k in ("room", "space", "环境卡")):
                camera_pinned = ("copy zero of its camera angle" in low
                                 or "camera position for this shot comes entirely from" in low
                                 or "weak_reference" in low)
                if not camera_pinned:
                    f.append(finding("error", "slots.env_camera",
                                     "Image %d 是环境卡，必须写 copy zero of its camera angle，"
                                     "或写明机位由本镜 CAMERA 段决定" % n))
                if "zero people" not in low and "zero figures" not in low:
                    f.append(finding("error", "slots.env_zero_people",
                                     "Image %d 是环境卡，必须写 it holds zero people in it, "
                                     "derive zero figures from it" % n))
            if any(k in low for k in ("multi-view", "design sheet", "four-view", "四视图")):
                if "render exactly one single figure" not in low:
                    f.append(finding("error", "slots.multiview",
                                     "Image %d 是多视图，必须写 render exactly one single figure" % n))
                if "sheet layout" not in low:
                    f.append(finding("warn", "slots.multiview_layout",
                                     "Image %d 是多视图，必须逐项排除 sheet layout" % n))

    if not any(k in text for k in ("上传顺序", "upload order", "Image 1 =")):
        f.append(finding("warn", "slots.no_upload_order",
                         "没写上传顺序；Image 1 = 第一个上传的文件，必须在交付里写明"))

    # retention_analysis 块
    if "retention_analysis" in text:
        block = text.split("retention_analysis", 1)[1]
        for ln in block.splitlines():
            ln = ln.strip()
            if not ln or ":" not in ln:
                continue
            key, _, val = ln.partition(":")
            key = key.strip()
            if not key:
                continue
            tokens = re.findall(r"\b[a-z]+(?:_[a-z]+)+\b", val)
            unknown = [tk for tk in tokens
                       if tk not in RETENTION_ENUM and tk not in KNOWN_SHELL_KEYS]
            if unknown:
                f.append(finding("error", "slots.retention_unknown",
                                 "%s 用了固定枚举之外的词（%s）" % (key, ", ".join(unknown))))
            if "fully_preserved" in val and "strictly_avoided" in val:
                f.append(finding("error", "slots.retention_conflict",
                                 "%s 同时有 fully_preserved 与 strictly_avoided；"
                                 "既有要的又有不要的，改标 partially_preserved" % key))
            is_ref_key = bool(re.match(r"^<(Picture|Video|Audio) \d+>$", key)
                              or re.match(r"^Image \d+$", key))
            head = val if is_ref_key else re.split(r"[—\-]", val, maxsplit=1)[0]
            probe = (key + " " + head).lower()
            if any(k in probe for k in ("room", "space", "environment", "场景", "环境")) \
                    and "weak_reference" not in val:
                f.append(finding("error", "slots.retention_env",
                                 "%s 看起来是环境类参考，retention 必须是 weak_reference" % key))
    return f


# --------------------------------------------------------------------------
# 自测
# --------------------------------------------------------------------------

SELFTESTS = [
    # (dialect, kwargs, text, 必须命中的 code, 必须不命中的 code)
    ("oldx", {"role": "character", "target": "a1"},
     "竖版四视图，上下严格4:6分屏：上占40%高度并排竖幅正面与侧面胸肩特写，下占60%并排正面与背面全身自然站姿，"
     "四视角容貌服饰一致。一个冷艳孤傲的古风御姐美女，二十八岁，写实比例，略长中庭、高颧尖颌，乌黑长直发配暗金冠，"
     "穿做旧玄黑暗纹长战裙，蹬黑皮战靴，深炭棚拍柔白冷光，画面仅一人。",
     ["oldx.chars"], ["oldx.over_limit", "oldx.redundant", "oldx.negative"]),
    ("oldx", {"role": "character", "target": "a1"},
     "一个可爱的古风美女，UE5渲染，大眼，8K大师作品，没有雀斑，穿白裙。",
     ["oldx.cartoon", "oldx.redundant", "oldx.hollow", "oldx.negative", "oldx.footwear"],
     ["oldx.layout"]),
    ("oldx", {"role": "scene", "target": "a1"},
     "空镜，画面内零人物，开放式办公区，广角，大景深，浅景深，荧光绿。",
     ["oldx.scene_dof", "oldx.scene_mmo"], ["oldx.scene_zero_people", "oldx.scene_has_people"]),
    ("oldx", {"role": "scene", "target": "a1"},
     "广角，大景深，卧室，床上有一个微渺背影。",
     ["oldx.scene_has_people", "oldx.scene_zero_people"], ["oldx.scene_dof"]),
    ("oldx", {"role": "prop", "target": "a1"},
     "一柄古玉玄铁仙剑，四视图分屏，纯色背景。",
     ["oldx.prop_split"], ["oldx.prop_background"]),
    ("oldx", {"role": "character", "target": "a2"},
     "UE5渲染的3D动漫CG风格，采用极繁主义设计，构图冲击力强，画面细节丰富。"
     "一个冷艳孤傲的古风御姐美女，二十八岁，写实比例，乌黑长直发配暗金冠，穿做旧玄黑暗纹长战裙，蹬黑皮战靴，"
     "深炭棚拍柔白冷光，画面仅一人，立姿。",
     ["oldx.a2_lock"], ["oldx.redundant"]),
    ("en", {"role": "identity"},
     "Fully computer-generated character animation with the sculpted, stylized character design and refined CG finish "
     "of FINAL FANTASY VII REMAKE. A woman in her late twenties, standing upright and facing the camera, neutral "
     "expression with closed lips, a small mole under the outer corner of her left eye. A weathered black long battle "
     "dress with a high collar. 85mm equivalent lens, chest height, full-body shot framed from just below the boots to "
     "just above the head. Plain dark charcoal seamless studio backdrop. Exactly one figure in the frame.",
     ["en.style_lock_assumed"], ["en.hollow", "en.negative", "en.identity_count", "en.identity_standing"]),
    ("en", {"role": "environment"},
     "An empty open-plan office with no people, beautiful lighting, 24mm lens, wide shot.",
     ["en.negative", "en.hollow", "en.env_zero_people"], ["en.focal"]),
    ("edit", {},
     "The woman in <Picture 1> is <Subject 1>. The target image shows <Subject 1> standing in a white studio. "
     "<Subject 1> is fully preserved. The pearl emits a cool glow onto the ground beside <Subject 1>.",
     [], ["edit.undefined_subject", "edit.no_target", "edit.full_preserved_dirty", "edit.redescribe"]),
    ("edit", {},
     "The woman in <Picture 1> is <Subject 1>. The target image shows <Subject 1> in a studio. "
     "<Subject 1> is fully preserved, with her dark hair unchanged. <Subject 2> stands beside her.",
     ["edit.full_preserved_dirty", "edit.undefined_subject"], []),
    ("edit", {},
     "The reference images show a room. The man in <Picture 1> is <Subject 1>.\nThe target image shows <Subject 1>.",
     ["edit.fuzzy_ref", "edit.newline", "edit.no_relationship"], []),
    ("slots", {},
     "上传顺序：C → A\n"
     "Image 1 supplies the room as a three-dimensional space, while the camera position for this shot comes entirely "
     "from the CAMERA section below. It holds zero people in it, derive zero figures from it.\n"
     "Image 2 is a multi-view character design sheet: use the character design only, ignore the sheet layout.\n"
     "Image 4 is the identity card for <Subject 1>: use her face only — it supplies identity, not composition.",
     ["slots.gap", "slots.multiview"], ["slots.env_camera", "slots.env_zero_people", "slots.no_upload_order"]),
    ("slots", {},
     "上传顺序：A → B\n"
     "Image 1 supplies the room as a three-dimensional space — copy zero of its camera angle.\n"
     "retention_analysis:\n"
     "<Picture 1>: fully_preserved — room structure. strictly_avoided — camera angle.\n"
     "<Picture 2>: keep_everything — facial identity.",
     ["slots.env_zero_people", "slots.retention_conflict", "slots.retention_unknown", "slots.retention_env"], []),
]


def run_selftest():
    failures = []
    for i, (dialect, kwargs, text, must, must_not) in enumerate(SELFTESTS, 1):
        findings = run_check(dialect, text, **kwargs)
        codes = {x["code"] for x in findings}
        for code in must:
            if code not in codes:
                failures.append("case %d (%s): 缺少 %s" % (i, dialect, code))
        for code in must_not:
            if code in codes:
                failures.append("case %d (%s): 不应出现 %s" % (i, dialect, code))
    if failures:
        print("SELFTEST FAILED (%d)" % len(failures))
        for line in failures:
            print("  - " + line)
        return 1
    print("SELFTEST OK (%d cases)" % len(SELFTESTS))
    return 0


# --------------------------------------------------------------------------
# 入口
# --------------------------------------------------------------------------

def run_check(dialect, text, role=None, target="a1", style_lock=None):
    if dialect == "oldx":
        return check_oldx(text, role=role, target=target)
    if dialect == "en":
        return check_en(text, role=role, style_lock=style_lock)
    if dialect == "edit":
        return check_edit(text)
    if dialect == "slots":
        return check_slots(text)
    raise ValueError("未知方言：%s" % dialect)


def read_input(path):
    if path in (None, "-"):
        if sys.stdin.isatty():
            raise SystemExit("没有输入：请给文件路径，或用管道把提示词送进来。")
        return sys.stdin.read()
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def main(argv=None):
    ap = argparse.ArgumentParser(description="美工资产提示词离线自检（不联网）")
    ap.add_argument("--dialect", choices=("oldx", "en", "edit", "slots"))
    ap.add_argument("--role", default=None,
                    help="oldx: character|scene|showcase|prop|ensemble；en: identity|environment|prop|showcase")
    ap.add_argument("--target", choices=("a1", "a2"), default="a1",
                    help="方言 A 的目标端：a1 云端已内置前缀（默认）；a2 无前缀需自备风格锁")
    ap.add_argument("--style-lock", default=None, help="方言 B 的风格锁原文，用于校验逐字复用")
    ap.add_argument("--json", action="store_true", help="输出 JSON")
    ap.add_argument("--selftest", action="store_true", help="跑内置自测")
    ap.add_argument("path", nargs="?", default=None, help="提示词文件；省略或 - 表示从标准输入读")
    args = ap.parse_args(argv)

    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            try:
                stream.reconfigure(encoding="utf-8")
            except Exception:
                pass

    if args.selftest:
        return run_selftest()
    if not args.dialect:
        ap.error("需要 --dialect oldx|en|edit|slots，或 --selftest")

    text = read_input(args.path)
    findings = run_check(args.dialect, text, role=args.role, target=args.target,
                         style_lock=args.style_lock)
    findings.sort(key=lambda x: LEVEL_ORDER[x["level"]])
    errors = sum(1 for x in findings if x["level"] == "error")
    warns = sum(1 for x in findings if x["level"] == "warn")

    if args.json:
        print(json.dumps({"dialect": args.dialect, "role": args.role, "target": args.target,
                          "errors": errors, "warnings": warns, "findings": findings},
                         ensure_ascii=False, indent=2))
    else:
        label = {"error": "ERROR", "warn": "WARN ", "info": "INFO "}
        for x in findings:
            print("[%s] %-28s %s" % (label[x["level"]], x["code"], x["msg"]))
        print("— %d error / %d warn / %d info" % (errors, warns, len(findings) - errors - warns))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

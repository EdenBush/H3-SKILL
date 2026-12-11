#!/usr/bin/env node
/**
 * check_prompt.mjs — 场景提示词的机械自检
 *
 * 用法：
 *   node scripts/check_prompt.mjs prompt.txt
 *   node scripts/check_prompt.mjs prompt.txt --duration 10
 *   node scripts/check_prompt.mjs --stdin < prompt.txt
 *   node scripts/check_prompt.mjs prompt.txt --json
 *
 * 退出码：0 全部通过（可有警告），1 存在失败项
 *
 * 机械检查只覆盖可判定的部分（段落完整性、时间码连续性、标记语法、计数声明、动作/术法证据提示）。
 * 下面三项必须人工过：一拍是否只推一件事、生理层是否错开、有没有不可拍摄的形容。
 */

import { readFileSync } from "node:fs";

const REQUIRED_SECTIONS = [
  { key: "CHARACTER", label: "CHARACTER" },
  { key: "TIMELINE", label: "TIMELINE" },
  { key: "CAMERA", label: "CAMERA" },
  { key: "PHYSIOLOGY PRIORITY", label: "PHYSIOLOGY PRIORITY" },
  { key: "CONSISTENCY LOCK", label: "CONSISTENCY LOCK" },
];

const TIMECODE_RE = /(\d{1,2}\.\d{1,2})\s*-\s*(\d{1,2}\.\d{1,2})\s*s\s*:/g;
const SHOT_RE = /\[Shot\s+(\d+)\]/g;

function parseArgs(argv) {
  const opts = { file: null, stdin: false, duration: 10, json: false };
  for (let i = 0; i < argv.length; i += 1) {
    const a = argv[i];
    if (a === "--stdin") opts.stdin = true;
    else if (a === "--json") opts.json = true;
    else if (a === "--duration") {
      const v = Number(argv[i + 1]);
      if (Number.isFinite(v) && v > 0) opts.duration = v;
      i += 1;
    } else if (!a.startsWith("--")) opts.file = a;
  }
  return opts;
}

function readInput(opts) {
  if (opts.stdin) return readFileSync(0, "utf8");
  if (!opts.file) {
    console.error("用法: node check_prompt.mjs <prompt.txt> [--duration 10] [--json]");
    process.exit(2);
  }
  return readFileSync(opts.file, "utf8");
}

function checkSections(text) {
  const results = [];
  for (const s of REQUIRED_SECTIONS) {
    const present = text.toUpperCase().includes(s.key);
    results.push({
      id: `section:${s.key}`,
      level: present ? "pass" : "fail",
      message: present ? `段落 ${s.label} 存在` : `缺少段落 ${s.label}`,
    });
  }
  return results;
}

function checkTimeline(text, duration) {
  const results = [];
  const beats = [];
  let m;
  TIMECODE_RE.lastIndex = 0;
  while ((m = TIMECODE_RE.exec(text)) !== null) {
    beats.push({ start: Number(m[1]), end: Number(m[2]), raw: m[0] });
  }

  if (beats.length === 0) {
    results.push({
      id: "timeline:empty",
      level: "fail",
      message: "找不到时间码，节拍段可能没写或格式不对（应为 0.00-1.20s: ...）",
    });
    return results;
  }

  if (beats[0].start !== 0) {
    results.push({
      id: "timeline:start",
      level: "fail",
      message: `第一个节拍应从 0.00 开始，实际是 ${beats[0].start.toFixed(2)}`,
    });
  }

  for (let i = 1; i < beats.length; i += 1) {
    const prev = beats[i - 1];
    const cur = beats[i];
    if (cur.start <= 0.001 && prev.end > 0.5) {
      results.push({
        id: `timeline:restart:${i}`,
        level: "fail",
        message: `时间码从 ${prev.end.toFixed(2)}s 回到 0.00s：正文里可能有两套时间码（TIMELINE + 镜头表/CAMERA）。只保留一套`,
      });
    } else if (cur.start < prev.end - 0.001) {
      results.push({
        id: `timeline:overlap:${i}`,
        level: "fail",
        message: `时间码重叠：${prev.end.toFixed(2)} → ${cur.start.toFixed(2)}`,
      });
    } else if (cur.start > prev.end + 0.001) {
      results.push({
        id: `timeline:gap:${i}`,
        level: "fail",
        message: `时间码有空洞：${prev.end.toFixed(2)} → ${cur.start.toFixed(2)}（会产生空白帧）`,
      });
    }
  }

  const last = beats[beats.length - 1];
  if (last.end > duration + 0.001) {
    results.push({
      id: "timeline:overflow",
      level: "fail",
      message: `最后一个节拍结束于 ${last.end.toFixed(2)}s，超过声明时长 ${duration}s`,
    });
  } else if (last.end < duration - 0.001) {
    results.push({
      id: "timeline:short",
      level: "warn",
      message: `最后一个节拍结束于 ${last.end.toFixed(2)}s，短于声明时长 ${duration}s（结尾会留空）`,
    });
  }

  const isAction = ACTION_WORDS.test(text);
  const expected = Math.ceil(duration / 1.2);
  const diff = Math.abs(beats.length - expected);
  if (!isAction && diff > 2) {
    results.push({
      id: "timeline:beatcount",
      level: "warn",
      message: `节拍数 ${beats.length} 与建议值 ${expected}（时长÷1.2 向上取整）相差 ${diff}，检查是否一拍塞了多个变化`,
    });
  }

  const shortest = beats.reduce((acc, b) => Math.min(acc, b.end - b.start), Infinity);
  if (shortest < 0.6) {
    results.push({
      id: "timeline:tooshort",
      level: "warn",
      message: `存在短于 0.6s 的节拍（最短 ${shortest.toFixed(2)}s），模型可能压成过渡帧`,
    });
  }

  if (!results.some((r) => r.level === "fail")) {
    results.push({
      id: "timeline:ok",
      level: "pass",
      message: `时间码连续，共 ${beats.length} 拍，0.00 → ${last.end.toFixed(2)}s`,
    });
  }
  return results;
}

function checkDialogue(text) {
  const results = [];
  const open = (text.match(/<d>/g) || []).length;
  const close = (text.match(/<\/d>/g) || []).length;

  if (open !== close) {
    results.push({
      id: "dialogue:unbalanced",
      level: "fail",
      message: `<d> 与 </d> 数量不匹配（${open} / ${close}）`,
    });
  } else if (open > 0) {
    results.push({
      id: "dialogue:balanced",
      level: "pass",
      message: `对白标记成对出现，共 ${open} 段`,
    });
  }

  const blocks = text.match(/<d>([\s\S]*?)<\/d>/g) || [];
  let missingLang = 0;
  let missingSpeaker = 0;
  for (const b of blocks) {
    if (!/\[[A-Za-z]+\]/.test(b)) missingLang += 1;
  }
  if (blocks.length > 0 && !/\(S\d\)|S\d\s*:/.test(text)) missingSpeaker = 1;

  if (missingLang > 0) {
    results.push({
      id: "dialogue:lang",
      level: "fail",
      message: `${missingLang} 段对白缺少语言标签，应为 <d>[Chinese] ...</d>`,
    });
  }
  if (missingSpeaker === 1) {
    results.push({
      id: "dialogue:speaker",
      level: "warn",
      message: "有对白但找不到说话人编号 (S1)，模型可能无法归属声音",
    });
  }
  return results;
}

function checkShotCuts(text) {
  const results = [];
  const shots = [];
  let m;
  SHOT_RE.lastIndex = 0;
  while ((m = SHOT_RE.exec(text)) !== null) {
    shots.push({ n: Number(m[1]), index: m.index });
  }

  const cutMissing = [];
  for (let i = 1; i < shots.length; i += 1) {
    const from = shots[i - 1].index;
    const to = shots[i].index;
    // 两种写法都接受：`At 00:03.000` 写在 [Shot N] 之前，或紧跟在 [Shot N] 之后
    // （后者是 h3-output-spec.md 推荐的官方写法，向后多取 80 字符以覆盖）
    const segment = text.slice(from, Math.min(text.length, to + 80));
    if (!/At\s+0\d:\d{2}\.\d{3}/.test(segment)) cutMissing.push(shots[i].n);
  }

  if (cutMissing.length > 0) {
    results.push({
      id: "shots:cutmissing",
      level: "fail",
      message: `Shot ${cutMissing.join(", ")} 缺少 "At 00:0X.000, the camera cuts to ..." 句式，切点不会准`,
    });
  } else if (shots.length > 1) {
    results.push({
      id: "shots:ok",
      level: "pass",
      message: `共 ${shots.length} 个镜头，切点句式齐全`,
    });
  }

  // 镜头密度：有台词要稳（台词窗口不能切），无台词要靠切镜提供节奏
  const shotCount = Math.max(shots.length, 1); // 无 [Shot N] 标签时，整条算 1 镜
  const hasDialogue = /<d>/.test(text);

  if (hasDialogue) {
    const isAction = ACTION_WORDS.test(text);
    const dialogueBlocks = (text.match(/<d>[\s\S]*?<\/d>/g) || []).length;
    if (isAction && dialogueBlocks <= 1 && shotCount <= 12) {
      results.push({
        id: "shots:density",
        level: "pass",
        message: `动作场单句台词，${shotCount} 镜内允许；确认台词窗口静止、脸可见、不跨切点`,
      });
    } else if (shotCount > 4) {
      results.push({
        id: "shots:density",
        level: "warn",
        message: `有台词的单元用了 ${shotCount} 镜。默认 2–4 镜，不设硬上限；超过 4 镜时每一刀必须换权力/信息/立场，台词窗口保持静止。若只是同一件事多切几刀，合并`,
      });
    }
  } else if (/first-person|POV|viewer.s own (right )?hand/i.test(text)) {
    // POV 单镜是合法选择：靠主观连续与画面内变化（焦点、呼吸起伏、手入画）维持注意力，不靠切
    results.push({
      id: "shots:pov",
      level: "pass",
      message: "POV 单镜，豁免镜头密度要求（但必须有画面内节奏：焦点变化 / 呼吸起伏 / 手入画）",
    });
  } else {
    const isAction = ACTION_WORDS.test(text);
    if (shotCount < 3) {
      results.push({
        id: "shots:density",
        level: "warn",
        message: `无台词的单元只有 ${shotCount} 镜，10 秒会拖沓（没有对白提供节奏，就靠切镜）。建议 3–5 镜`,
      });
    } else if (isAction && shotCount > 12) {
      results.push({
        id: "shots:density",
        level: "warn",
        message: `动作场用了 ${shotCount} 镜；痛感/高燃默认 8–12，超过 12 观众来不及看清，除非是纯快剪蒙太奇`,
      });
    } else if (isAction && shotCount >= 8) {
      results.push({
        id: "shots:density",
        level: "pass",
        message: `高密度动作：${shotCount} 镜；确认每镜一个独立任务、重击跨 2–3 镜、速度阶跃时镜头锁定`,
      });
    } else if (!isAction && shotCount > 7) {
      results.push({
        id: "shots:density",
        level: "warn",
        message: `无台词单元用了 ${shotCount} 镜；默认 3–5，设计版 5–7。超过 7 镜每镜必须有独立新信息，否则会切成碎片`,
      });
    }
  }

  return results;
}

function checkLock(text) {
  const results = [];
  // 人数锁是真有用的：防止模型凭空造出第三个人。保留。
  const hasHeadcount = /exactly\s+(one|two|three)\s+(woman|man|figure|person|people|women|men|figures)/i.test(text);

  // 肢体数量锁（two arms / ten fingers / two legs）不再是必需项。
  // H3 的空间语义理解足以避免"融化"和"多一条胳膊"；写这些只会挤占注意力。
  // 这里不检查、不提示，避免逆向诱导 agent 往上写。

  if (!hasHeadcount) {
    results.push({
      id: "lock:headcount",
      level: "warn",
      message: "一致性锁里没有人数约束（exactly one woman / exactly two figures）。人数锁能防凭空造人，建议补上",
    });
  } else {
    results.push({
      id: "lock:headcount",
      level: "pass",
      message: "一致性锁含人数约束",
    });
  }

  // 状态锁：位置、重心、承重、动作延续
  if (!/never changes|stays fixed|stays unchanged|stays on|weight stays|remains|holds|keeps her|keeps his/i.test(text)) {
    results.push({
      id: "lock:pose",
      level: "warn",
      message: "找不到状态锁句式（position stays fixed / the pose never changes / keeps her weight on ...）",
    });
  }
  return results;
}

// 这些短语里的否定词是合法指令（描述一个确定状态），不算负向提示词残留
const BENIGN_NEGATIVES = [
  /no cuts/gi,
  /no zoom/gi,
  /no hunting/gi,
  /no other figures/gi,
  /no additional/gi,
  /no more than/gi,
  /no music/gi,
];

function checkNegativePhrasing(text) {
  const results = [];
  const hits = [];
  const lines = text.split(/\r?\n/);
  const patterns = [/\bno\s+[a-z]/i, /\bwithout\s+[a-z]/i, /\bdo not\b/i, /\bdon't\b/i, /\bnever\b/i];

  for (const line of lines) {
    const trimmed = line.trim();
    if (!trimmed || trimmed.startsWith("CONSISTENCY")) continue;

    let probe = trimmed;
    for (const benign of BENIGN_NEGATIVES) probe = probe.replace(benign, " ");

    for (const p of patterns) {
      if (p.test(probe)) {
        hits.push(trimmed.slice(0, 80));
        break;
      }
    }
  }

  if (hits.length > 0) {
    results.push({
      id: "negative:phrasing",
      level: "warn",
      message: `发现 ${hits.length} 处否定式措辞，H3 没有负向分支，建议改为正向的确定状态。示例：${hits[0]}`,
    });
  }
  return results;
}

// 剧集里每个单元对模型都是一次从零生成：指向"上一镜"的表述没有参照物，是空词。
// 只检测明确的跨条引用，避免误伤条内合法的 "the frame holds still" 这类写法。
const CROSS_SHOT_PATTERNS = [
  /continuing from the previous shot/gi,
  /from the previous shot/gi,
  /previous shot/gi,
  /the last shot/gi,
  /back in the same room/gi,
  /return to the same room/gi,
  /same as before/gi,
  /as before/gi,
];

function checkCrossShotReference(text) {
  const hits = [];
  for (const p of CROSS_SHOT_PATTERNS) {
    const m = text.match(p);
    if (m) hits.push(...m.map((s) => s.toLowerCase()));
  }
  if (hits.length === 0) return [];
  // 长的匹配优先，去掉被包含的短匹配，避免 "previous shot" 刷屏
  const uniq = [...new Set(hits)]
    .sort((a, b) => b.length - a.length)
    .filter((s, i, arr) => !arr.slice(0, i).some((longer) => longer.includes(s)));
  return [
    {
      id: "series:crossref",
      level: "warn",
      message: `发现 ${hits.length} 处跨条引用（${uniq.slice(0, 3).join(" / ")}）。H3 每个单元独立生成，这类表述在跨条时没有参照物，应改成对当前状态的直接描述。`,
    },
  ];
}

function checkSlotDeclaration(text) {
  const results = [];
  const firstHundred = text.slice(0, 400).toLowerCase();
  const mentionsImage = /image\s*1|picture\s*1|<picture\s*1>/.test(firstHundred);
  if (mentionsImage && !/ignore/.test(firstHundred)) {
    results.push({
      id: "slot:ignore",
      level: "warn",
      message: "开头提到参考图但没有 ignore 从句，槽位职责可能不明确",
    });
  }
  if (/multi-view|character design sheet|three standing views/i.test(text) && !/exactly one single figure/i.test(text)) {
    results.push({
      id: "slot:sheet",
      level: "fail",
      message: "识别到多视图设定图但缺少 render exactly one single figure，可能输出三联排站姿",
    });
  }
  return results;
}

function checkCameraConflict(text) {
  const results = [];
  const idx = text.search(/CAMERA\s*:/i);
  if (idx === -1) return results;

  // 取 CAMERA 段落到下一个全大写段落名为止
  const rest = text.slice(idx);
  const nextSection = rest.slice(10).search(/\n[A-Z][A-Z ]{5,}:/);
  const section = nextSection === -1 ? rest : rest.slice(0, 10 + nextSection);

  const up = /looking up|tilted up|from below|looking up along/i.test(section);
  const down = /top-down|looking down|tilted down|overhead/i.test(section);

  if (up && down) {
    results.push({
      id: "camera:conflict",
      level: "fail",
      message: "CAMERA 段内同时出现仰拍与俯拍指令，模型会在一段里给出多个机位",
    });
  } else {
    results.push({
      id: "camera:ok",
      level: "pass",
      message: "机位方向唯一",
    });
  }
  return results;
}

function checkPerformanceLeaks(text) {
  const results = [];
  const facs = text.match(/\bFACS\b|\bAU\d{1,2}\b/g);
  if (facs) {
    results.push({
      id: "performance:facs",
      level: "fail",
      message: `发现 FACS/AU 编号（${[...new Set(facs)].join(", ")}）；正文不写解剖代码，改成可见的眼/眉/下颌/喉结动作`,
    });
  }
  const stage = text.match(/\[\s*(?:停顿|静默|微顿)[^\]]*\]/g);
  if (stage) {
    results.push({
      id: "performance:stage-notation",
      level: "warn",
      message: `发现舞台停顿标签（${stage[0]}）；H3 正文用时间码或拆 <d>，不写方括号标签`,
    });
  }
  return results;
}

// 动作/术法场：正文出现打斗/特效语言，却找不到接触或后果证据，通常意味着四图没对账。
// 只提示，不判失败：追逐、纯蓄力、纯氛围场可能合法地没有接触。
const ACTION_WORDS = /\b(?:fight|fights|fighting|punch|punches|punched|kick|kicks|kicked|strike|strikes|struck|slash|slashes|stab|stabs|tackle|tackles|grapple|dodge|dodges|parry|parries|magic|spell|spells|energy|blast|shockwave|lightning|fireball|barrier|shield|ribbon|blade|weapon)\b/i;
const CONTACT_WORDS = /\b(?:hits?|strikes?|slams?|lands?|connects?|collides?|collision|blocks?|parries|impact|contact|knocks?|throws?|breaks?|cracks?|shatters?|dents?|bends?|wraps?|grabs?|grips?|clashes?)\b/i;
const CONSEQUENCE_WORDS = /\b(?:stumbles?|slides?|falls?|recoils?|staggers?|bends?|cracks?|shatters?|sparks?|smoke|debris|scorch|dent|blood|bruise|burn|dust|shards?|shattered|stained)\b/i;

function checkActionEvidence(text) {
  if (!ACTION_WORDS.test(text)) return [];
  const hasContact = CONTACT_WORDS.test(text);
  const hasConsequence = CONSEQUENCE_WORDS.test(text);
  if (hasContact && hasConsequence) {
    return [{ id: "action:evidence", level: "pass", message: "检测到动作/特效语言，接触与后果证据齐全" }];
  }
  const missing = [];
  if (!hasContact) missing.push("接触/命中");
  if (!hasConsequence) missing.push("后果/环境反应");
  return [{
    id: "action:evidence",
    level: "warn",
    message: `检测到动作/特效语言，但缺少${missing.join("与")}证据。检查四图对账：B 图接触点/受击反应，E 图触/果/留（execution-audit.md）`,
  }];
}

// 声音不是"有 overall_soundscape 就行"：只有底噪、没有时间码事件，动作和画面会脱节。
const SOUND_EVENT_RE = /(?:at|At)\s+\d{1,2}[:.]\d{1,2}|\d{1,2}\.\d{2}\s*s/;
const SOUND_ACTION_WORDS = /\b(?:hit|hits|impact|crash|crack|cracks|shatter|shatters|clang|thud|rumble|breath|breaths|grind|squeal|snap|snaps|tear|tears|burst|bursts)\b/i;

function checkSoundscape(text) {
  const idx = text.search(/overall_soundscape\s*:/i);
  if (idx === -1) {
    return [{ id: "sound:missing", level: "fail", message: "缺少 overall_soundscape：H3 需要底噪 + 事件层" }];
  }
  const after = text.slice(idx);
  const next = after.slice(18).search(/\n\s*(?:non_diegetic_music|[A-Z][A-Z ]{4,})\s*:/);
  const section = next === -1 ? after : after.slice(0, 18 + next);
  if (!SOUND_EVENT_RE.test(section)) {
    return [{ id: "sound:event", level: "warn", message: "overall_soundscape 没有时间码事件；只有底噪，动作与画面会脱节" }];
  }
  if (ACTION_WORDS.test(text) && !SOUND_ACTION_WORDS.test(section)) {
    return [{ id: "sound:action", level: "warn", message: "动作场 soundscape 缺少接触/冲击/呼吸事件；检查命中声、布料声、脚步、耳鸣/静音" }];
  }
  return [{ id: "sound:ok", level: "pass", message: "soundscape 含时间码事件层" }];
}

// 动作场背景死了，是"画面像棚拍"的最常见原因；只提示，不判失败。
function checkWorldDynamics(text) {
  if (!ACTION_WORDS.test(text)) return [];
  const dynamics = /\b(?:train|carriage|subway|sway|sways|rock|rocks|lurch|lurches|brake|brakes|tunnel|flicker|flickers|sweep|sweeps|dust|steam|smoke|wind|rain|seat|cushion|handrail|pole|door|window|debris|shard|shards)\b/i;
  if (dynamics.test(text)) {
    return [{ id: "world:dynamics", level: "pass", message: "检测到动作场的可见世界动态" }];
  }
  return [{
    id: "world:dynamics",
    level: "warn",
    message: "动作场没有可见世界动态（列车/灯光/尘/座椅/门窗/碎片）；背景会像被按了暂停。补 W# 时间线与每镜动态",
  }];
}

function isSixPartShell(text) {
  return /subject_definitions\s*:/i.test(text);
}

function runChecks(text, duration) {
  return [
    ...checkSections(text),
    ...checkTimeline(text, duration),
    ...checkDialogue(text),
    ...checkShotCuts(text),
    ...checkCameraConflict(text),
    ...checkLock(text),
    ...checkSlotDeclaration(text),
    ...checkNegativePhrasing(text),
    ...checkCrossShotReference(text),
    ...checkPerformanceLeaks(text),
    ...checkActionEvidence(text),
    ...checkSoundscape(text),
    ...checkWorldDynamics(text),
  ];
}

function runUnitChecks(text, duration) {
  if (!isSixPartShell(text)) return runChecks(text, duration);
  // 六段壳（Ref2VA）没有三字段的段落名与逐拍时间码；只跑不依赖这些结构的检查。
  return [
    { id: "shell:six", level: "pass", message: "六段壳（Ref2VA）：三字段段落 / 时间码检查跳过" },
    ...checkSlotDeclaration(text),
    ...checkPerformanceLeaks(text),
    ...checkActionEvidence(text),
    ...checkSoundscape(text),
    ...checkWorldDynamics(text),
    ...checkShotCuts(text),
    ...checkNegativePhrasing(text),
    ...checkCrossShotReference(text),
  ];
}

function run() {
  const opts = parseArgs(process.argv.slice(2));
  const text = readInput(opts);

  const results = runUnitChecks(text, opts.duration);

  const fails = results.filter((r) => r.level === "fail");
  const warns = results.filter((r) => r.level === "warn");
  const passes = results.filter((r) => r.level === "pass");

  if (opts.json) {
    console.log(JSON.stringify({ duration: opts.duration, fails, warns, passes, ok: fails.length === 0 }, null, 2));
  } else {
    for (const r of passes) console.log(`  ok   ${r.message}`);
    for (const r of warns) console.log(`  warn ${r.message}`);
    for (const r of fails) console.log(`  FAIL ${r.message}`);
    console.log("");
    console.log(`通过 ${passes.length} / 警告 ${warns.length} / 失败 ${fails.length}`);
    console.log("机械检查之外仍需人工确认：一拍只推一件事、生理层彼此错开、没有不可拍摄的形容。");
  }

  process.exit(fails.length === 0 ? 0 : 1);
}

run();

# -*- coding: utf-8 -*-
from pathlib import Path
p = Path(r"E:\NowChange\ItemChangeWorld\src\script\module\skillBattle\realm\RealmEngine.ts")
text = p.read_text(encoding="utf-8")

def swap(old, new, label):
    global text
    if old not in text:
        raise SystemExit("missing " + label)
    text = text.replace(old, new, 1)

swap(
"""        raw += consumeEdge(state, attacker);
        raw += consumeDrum(state, attacker);
        if (attacker.emberArmed && state.stepIndex <= attacker.emberUntil) { raw += 10; attacker.emberArmed = false; reveal(attacker, "WT08"); }
        if (has(attacker, "DT06")) { raw += stats.armor * 0.15; reveal(attacker, "DT06"); }
        if (has(attacker, "WT02") && state.snap[attacker.side].ratio <= 0.4) { pct += 0.25; reveal(attacker, "WT02"); }
        if (has(attacker, "WT03") && order.nth % 4 === 0) { pct += 0.4; reveal(attacker, "WT03"); }
        if (has(attacker, "WT05") && target.ratio <= 0.3) { pct += 0.3; reveal(attacker, "WT05"); }
        if (has(attacker, "WT06") && defender.statuses.some(row => row.group === "poison" || row.group === "burn")) { pct += 0.18; reveal(attacker, "WT06"); }
        if (attacker.templateId === "E001" && order.nth % 4 === 0) raw += 12;
        if (has(attacker, "WT07")) { pierce = 0.2; reveal(attacker, "WT07"); }
        raw *= 1 + pct;""",
"""        raw += consumeEdge(state, attacker);
        raw += consumeDrum(state, attacker);
        const hone = attacker.hone;
        if (hone && state.stepIndex <= hone.until && hone.charges > 0) {
            // 加在百分比之前，数值在施放时已经写死，这里不再吃灵性。
            raw += hone.bonus;
            pierce = Math.max(pierce, hone.pierce);
            hone.charges -= 1;
            if (hone.charges <= 0) attacker.hone = null;
        }
        const bloom = attacker.bloom;
        if (bloom && !bloom.used && state.stepIndex <= bloom.until) {
            raw += bloom.bonus;
            bloom.used = true;
        }
        if (attacker.emberArmed && state.stepIndex <= attacker.emberUntil) { raw += 10; attacker.emberArmed = false; reveal(attacker, "WT08"); }
        if (has(attacker, "DT06")) { raw += stats.armor * 0.15; reveal(attacker, "DT06"); }
        if (has(attacker, "WT02") && state.snap[attacker.side].ratio <= 0.4) { pct += 0.25; reveal(attacker, "WT02"); }
        if (has(attacker, "WT03") && order.nth % 4 === 0) { pct += 0.4; reveal(attacker, "WT03"); }
        if (has(attacker, "WT05") && target.ratio <= 0.3) { pct += 0.3; reveal(attacker, "WT05"); }
        if (has(attacker, "WT06") && defender.statuses.some(row => row.group === "poison" || row.group === "burn")) { pct += 0.18; reveal(attacker, "WT06"); }
        if (attacker.templateId === "E001" && order.nth % 4 === 0) raw += 12;
        if (has(attacker, "WT07")) { pierce = Math.max(pierce, 0.2); reveal(attacker, "WT07"); }
        raw *= 1 + pct;""",
"buildBasic")

swap(
"""        if (flat.charges <= 0) defender.flatGuard = null;
    }
    return Math.max(0, damage);
}""",
"""        if (flat.charges <= 0) defender.flatGuard = null;
    }
    damage = applyParry(state, defender, hit, damage);
    damage = applyStake(state, defender, hit, damage);
    return Math.max(0, damage);
}""",
"guard")

swap(
"""function applyCasts(state: RealmState): void {
    grantDueShields(state);""",
"""function applyCasts(state: RealmState): void {
    grantDueShields(state);
    settleScripts(state);""",
"applyCasts")

swap(
"""        applySpiritCast(state, cast);
        scheduleOffense(state, cast);
    }""",
"""        applySpiritCast(state, cast);
        scheduleOffense(state, cast);
        applyMystic(state, cast);
    }""",
"mystic call")

marker = "function armEdge(unit: CombatUnit, until: number, amount: number): void {"
insert = r'''function floorStable(value: number): number {
    const nearest = Math.round(value);
    if (Math.abs(value - nearest) < 1e-4) return nearest;
    return Math.floor(value + 1e-9);
}

/** 玄阶的伤害、治疗和护盾在施放时锁定灵性与令旗，再向下取整。 */
function mysticPower(cast: PlannedCast, amount: number): number {
    return floorStable(scale(cast, amount) * (1 + (cast.banner || 0)));
}

function refreshCombatStat(state: RealmState, target: CombatUnit, name: string, group: "buff" | "debuff", stat: CombatStat, value: number, until: number, source: string): void {
    const found = target.statuses.find(row => row.name === name && row.group === group && row.stat === stat);
    if (found) {
        found.untilStep = until;
        found.value = value;
        return;
    }
    target.statuses.push({
        uid: state.uid++, name, group, stat, value, untilStep: until, dispellable: true,
        cleansable: group === "debuff", created: state.stepIndex, sourceId: source,
    });
}

/** 停攻时不加进度。溢出按凡阶迅疾，每满一条结算一次普攻。 */
function pushProgress(state: RealmState, unit: CombatUnit, ratio: number): void {
    if (ratio <= 0 || attackHalted(state, unit)) return;
    unit.progress += Math.round(ratio * PROG_SCALE);
    while (unit.progress >= PROG_SCALE) {
        unit.progress -= PROG_SCALE;
        state.basics.push({
            side: unit.side,
            nth: unit.basicCount + state.basics.filter(row => row.side === unit.side).length + 1,
            created: state.seq++,
        });
    }
}

function spellHit(state: RealmState, cast: PlannedCast, raw: number, delay: number, segment: number, extra: Partial<HitInst> = {}): void {
    const hit = blankHit(state.stepIndex + Math.round(delay * 100), cast.def.id, cast.side, other(cast.side), raw, "spell", segment);
    hit.castIndex = cast.castIndex;
    hit.direct = cast.def.direct;
    queueHit(state, Object.assign(hit, extra));
}

function settleScripts(state: RealmState): void {
    const due = state.scripts.filter(row => row.step <= state.stepIndex);
    state.scripts = state.scripts.filter(row => row.step > state.stepIndex);
    for (const row of due) {
        const foe = unitOf(state, row.to);
        if (foe.hp <= 0) continue;
        const low = foe.maxHp > 0 && foe.hp / foe.maxHp <= row.ratio + 1e-9;
        const hit = blankHit(state.stepIndex, row.source, row.from, row.to, low ? row.finish : row.normal, "spell", 2);
        hit.castIndex = row.castIndex;
        hit.direct = true;
        hit.shred = low ? row.shred : 0;
        queueHit(state, hit);
    }
}

/** 反戈只挡下一次直接攻击。伤害已经被打成 0 时不消耗，成功后的反击留到后续阶段。 */
function applyParry(state: RealmState, defender: CombatUnit, hit: HitInst, damage: number): number {
    const parry = defender.parry;
    if (!parry || state.stepIndex > parry.until || damage <= 0 || !hit.direct || hit.kind === "dot") return damage;
    const cut = Math.min(damage, damage * parry.ratio, parry.cap);
    if (cut <= 0) return damage;
    damage -= cut;
    hit.reduced += cut;
    defender.parry = null;
    state.counters.push({ from: defender.side, to: hit.from, raw: parry.counter, source: parry.source });
    return damage;
}

/** 伏桩按次抵消直接攻击。没挡住就不扣次数；停攻时仍抵伤，但不推进自己。 */
function applyStake(state: RealmState, defender: CombatUnit, hit: HitInst, damage: number): number {
    const stake = defender.stake;
    if (!stake || state.stepIndex > stake.until || stake.charges <= 0 || damage <= 0 || !hit.direct || hit.kind === "dot") return damage;
    const cut = Math.min(damage, stake.amount);
    if (cut <= 0) return damage;
    damage -= cut;
    hit.reduced += cut;
    stake.charges -= 1;
    pushProgress(state, defender, stake.progress);
    if (stake.charges <= 0) defender.stake = null;
    return damage;
}

/** 玄阶复合效果。伤害、治疗和护盾向下取整；属性加减和额外普攻不再放大。 */
function applyMystic(state: RealmState, cast: PlannedCast): void {
    const unit = unitOf(state, cast.side);
    const foe = unitOf(state, other(cast.side));
    const def = cast.def;
    const until = (seconds: number) => state.stepIndex + Math.round(seconds * 100);
    const debuff = (name: string, stat: CombatStat, value: number, seconds: number) => {
        refreshCombatStat(state, foe, name, "debuff", stat, -Math.abs(value), until(seconds), def.id);
    };
    if (def.kind === "thunder") {
        const cut = def.shred ?? 15;
        const seconds = def.duration ?? 8;
        debuff(`${def.name}·削甲`, def.stat ?? "armor", cut, seconds);
        const armor = Math.max(0, currentStats(state, foe).armor);
        const head = def.amount ?? 40;
        const tail = def.alt ?? 12;
        const tails = def.ticks ?? 4;
        const weights = [head, ...Array.from({ length: tails }, () => tail)];
        const base = weights.reduce((sum, weight) => sum + weight, 0);
        const total = floorStable(mysticPower(cast, base) * 50 / (50 + armor));
        let used = 0;
        const gap = def.delay ?? 0.5;
        weights.forEach((weight, index) => {
            const last = index === weights.length - 1;
            const part = last ? total - used : Math.floor(total * weight / base + 1e-9);
            used += part;
            spellHit(state, cast, part, gap * index, index + 1, { pierce: 1, direct: true });
        });
    }
    if (def.kind === "parry") {
        unit.parry = {
            until: until(def.duration ?? 6), ratio: def.ratio ?? 0.75, cap: def.cap ?? 80,
            counter: mysticPower(cast, def.amount ?? 40), source: def.id,
        };
    }
    if (def.kind === "hone") {
        unit.hone = { until: until(def.duration ?? 8), bonus: def.amount ?? 18, pierce: def.pierce ?? 0.5, charges: def.ticks ?? 3 };
    }
    if (def.kind === "poisonStrike") {
        spellHit(state, cast, mysticPower(cast, def.amount ?? 30), 0, 1, { direct: true });
        applyDot(state, foe, def.name, "poison", mysticPower(cast, def.alt ?? 12), def.ticks ?? 5, true, def.id);
        debuff(`${def.name}·降攻`, def.stat ?? "atk", def.cap ?? 10, def.duration ?? 8);
    }
    if (def.kind === "bloom") {
        heal(state, unit, mysticPower(cast, def.amount ?? 60), def.id);
        unit.bloom = {
            until: until(def.duration ?? 8), heal: mysticPower(cast, def.alt ?? 35), bonus: def.cap ?? 20,
            source: def.id, used: false,
        };
    }
    if (def.kind === "cocoon") {
        const uid = state.uid;
        addShield(state, unit, mysticPower(cast, def.amount ?? 75), until(def.duration ?? 8), def.id, "talisman");
        unit.cocoon = { uid, heal: mysticPower(cast, def.alt ?? 35), source: def.id, broken: false };
    }
    if (def.kind === "wither") {
        debuff(`${def.name}·降速`, def.stat ?? "speed", def.cap ?? 4, def.duration ?? 8);
        heal(state, unit, mysticPower(cast, def.amount ?? 30), def.id);
        applyDot(state, unit, def.name, "hot", mysticPower(cast, def.alt ?? 10), def.ticks ?? 6, false, def.id);
    }
    if (def.kind === "frost") {
        spellHit(state, cast, mysticPower(cast, def.amount ?? 72), 0, 1, { direct: true });
        debuff(`${def.name}·降速`, def.stat ?? "speed", def.cap ?? 4, def.duration ?? 8);
    }
    if (def.kind === "tide") {
        heal(state, unit, mysticPower(cast, def.amount ?? 55), def.id);
        addShield(state, unit, mysticPower(cast, def.alt ?? 60), until(def.duration ?? 6), def.id, "talisman");
    }
    if (def.kind === "clepsydra") {
        pushProgress(state, unit, def.amount ?? 0.7);
        if (!controlLocked(foe, state.stepIndex)) {
            const pauseUntil = until(def.duration ?? 1.5);
            foe.pauseUntil = pauseUntil;
            armControl(foe, state.stepIndex, pauseUntil, pauseUntil + 300);
        }
    }
    if (def.kind === "wash") {
        for (let count = def.ticks ?? 2; count > 0; count -= 1) removeBest(unit, "debuff");
        heal(state, unit, mysticPower(cast, def.amount ?? 80), def.id);
    }
    if (def.kind === "brand") {
        spellHit(state, cast, mysticPower(cast, def.amount ?? 46), 0, 1, { direct: true });
        applyDot(state, foe, def.name, "burn", mysticPower(cast, def.alt ?? 10), def.ticks ?? 4, true, def.id);
    }
    if (def.kind === "melt") {
        spellHit(state, cast, mysticPower(cast, def.amount ?? 72), 0, 1, { direct: true });
        foe.weaken = { until: until(def.duration ?? 8), ratio: def.ratio ?? 0.6, charges: def.ticks ?? 2 };
    }
    if (def.kind === "beacon") {
        putStat(state, unit, def);
        unit.beacon = { until: until(def.duration ?? 8), amount: mysticPower(cast, def.alt ?? 14), ticks: def.ticks ?? 4, source: def.id, used: false };
    }
    if (def.kind === "emberDash") {
        spellHit(state, cast, mysticPower(cast, def.amount ?? 44), 0, 1, { direct: true });
        spellHit(state, cast, mysticPower(cast, def.alt ?? 34), def.delay ?? 1.5, 2, { direct: true });
        pushProgress(state, unit, def.shred ?? 0.6);
    }
    if (def.kind === "quake") {
        spellHit(state, cast, mysticPower(cast, def.amount ?? 72), 0, 1, { direct: true });
        if (!controlLocked(foe, state.stepIndex) && foe.progress > 0) {
            const before = foe.progress;
            foe.progress = Math.max(0, foe.progress - Math.round((def.shred ?? 0.6) * PROG_SCALE));
            if (foe.progress < before) armControl(foe, state.stepIndex, state.stepIndex, state.stepIndex + 300);
        }
    }
    if (def.kind === "rampart") {
        addShield(state, unit, mysticPower(cast, def.amount ?? 70), until(def.duration ?? 8), def.id, "talisman");
        refreshCombatStat(state, unit, `${def.name}·护甲`, "buff", def.stat ?? "armor", def.alt ?? 18, until(def.delay ?? 10), def.id);
    }
    if (def.kind === "plummet") {
        const seconds = def.duration ?? 8;
        debuff(`${def.name}·降攻`, "atk", def.amount ?? 12, seconds);
        debuff(`${def.name}·降速`, "speed", def.alt ?? 4, seconds);
    }
    if (def.kind === "stake") {
        addShield(state, unit, mysticPower(cast, def.amount ?? 45), until(def.duration ?? 6), def.id, "talisman");
        unit.stake = { until: until(def.delay ?? 8), amount: def.alt ?? 25, charges: def.ticks ?? 3, progress: def.ratio ?? 0.2 };
    }
    if (def.kind === "mirror") {
        for (let count = def.ticks ?? 2; count > 0; count -= 1) removeBest(foe, "buff");
        spellHit(state, cast, mysticPower(cast, def.amount ?? 74), 0, 1, { direct: true });
    }
    if (def.kind === "verdict") {
        spellHit(state, cast, mysticPower(cast, def.amount ?? 52), 0, 1, { direct: true });
        state.scripts.push({
            step: until(def.delay ?? 2), kind: "verdict", from: cast.side, to: foe.side, source: def.id,
            normal: mysticPower(cast, def.alt ?? 32), finish: mysticPower(cast, def.ratio ?? 56),
            shred: def.pierce ?? 35, ratio: def.shred ?? 0.4, castIndex: cast.castIndex,
        });
    }
    if (def.kind === "stepStar") {
        putStat(state, unit, def);
        pushProgress(state, unit, def.ratio ?? 0.75);
    }
    if (def.kind === "ward") {
        unit.statuses = unit.statuses.filter(row => !((row.group === "poison" || row.group === "burn") && row.cleansable));
        addShield(state, unit, mysticPower(cast, def.amount ?? 80), until(def.duration ?? 8), def.id, "talisman");
    }
}

'''
if marker not in text:
    raise SystemExit("armEdge missing")
if "function applyMystic" in text:
    raise SystemExit("applyMystic already present")
text = text.replace(marker, insert + marker, 1)

swap(
"""            if (unit.hp > 0 && unit.leech && state.stepIndex <= unit.leech.until && unit.leech.charges > 0) {
                const times = Math.min(basics.length, unit.leech.charges);
                for (let index = 0; index < times; index += 1) heal(state, unit, unit.leech.amount, unit.leech.source);
                unit.leech.charges -= times;
                if (unit.leech.charges <= 0) unit.leech = null;
            }
        }""",
"""            if (unit.hp > 0 && unit.leech && state.stepIndex <= unit.leech.until && unit.leech.charges > 0) {
                const times = Math.min(basics.length, unit.leech.charges);
                for (let index = 0; index < times; index += 1) heal(state, unit, unit.leech.amount, unit.leech.source);
                unit.leech.charges -= times;
                if (unit.leech.charges <= 0) unit.leech = null;
            }
            if (unit.hp > 0 && unit.bloom?.used) {
                const bloom = unit.bloom;
                unit.bloom = null;
                heal(state, unit, bloom.heal, bloom.source);
            }
            const beacon = unit.beacon;
            if (unit.hp > 0 && beacon && !beacon.used && state.stepIndex <= beacon.until) {
                beacon.used = true;
                applyDot(state, unitOf(state, other(unit.side)), "烽燧灼烧", "burn", beacon.amount, beacon.ticks, true, beacon.source);
            }
        }""",
"follow basics")

swap(
"""    if (alive.length === 2) {
        bossThresholds(state, state.enemy);
        eliteThresholds(state, state.enemy);
    }
    state.pending = [];
}""",
"""    for (const counter of state.counters) {
        const attacker = unitOf(state, counter.from);
        const defender = unitOf(state, counter.to);
        if (attacker.hp <= 0 || defender.hp <= 0) continue;
        const armor = Math.max(0, currentStats(state, defender).armor);
        const damage = floorStable(counter.raw * 50 / (50 + armor));
        const absorbed = absorb(defender, damage);
        const life = Math.min(defender.hp, Math.max(0, damage - absorbed));
        defender.hp = Math.max(0, defender.hp - life);
        defender.minHp = Math.min(defender.minHp, defender.hp);
        if (defender.charge && life > 0) defender.charge.damageTaken += life;
        log(state, {
            from: counter.from, to: counter.to, sourceId: counter.source, raw: counter.raw,
            reduced: Math.max(0, counter.raw - damage), shield: absorbed, life, hp: defender.hp, note: "反击",
        });
    }
    state.counters = [];
    for (const unit of [state.player, state.enemy]) {
        if (unit.cocoon?.broken && unit.hp > 0) {
            const cocoon = unit.cocoon;
            unit.cocoon = null;
            heal(state, unit, cocoon.heal, cocoon.source);
        }
    }
    if (alive.length === 2) {
        bossThresholds(state, state.enemy);
        eliteThresholds(state, state.enemy);
    }
    state.pending = [];
}""",
"follow counters")

swap(
"""        if (unit.dynamicArmor && state.stepIndex > unit.dynamicArmor.until) unit.dynamicArmor = null;
        if (unit.pauseUntil >= 0 && state.stepIndex > unit.pauseUntil) unit.pauseUntil = -1;""",
"""        if (unit.dynamicArmor && state.stepIndex > unit.dynamicArmor.until) unit.dynamicArmor = null;
        if (unit.hone && state.stepIndex > unit.hone.until) unit.hone = null;
        if (unit.parry && state.stepIndex > unit.parry.until) unit.parry = null;
        if (unit.bloom && state.stepIndex > unit.bloom.until) unit.bloom = null;
        if (unit.beacon && state.stepIndex > unit.beacon.until) unit.beacon = null;
        if (unit.stake && state.stepIndex > unit.stake.until) unit.stake = null;
        if (unit.cocoon && !unit.shields.some(row => row.uid === unit.cocoon.uid)) unit.cocoon = null;
        if (unit.pauseUntil >= 0 && state.stepIndex > unit.pauseUntil) unit.pauseUntil = -1;""",
"expire")

p.write_text(text, encoding="utf-8", newline="\n")
print("engine patched", text.count("function applyMystic"))

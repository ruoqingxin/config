# -*- coding: utf-8 -*-
from pathlib import Path
p = Path(r"E:\NowChange\ItemChangeWorld\tools\realm-combat.test.cjs")
text = p.read_text(encoding="utf-8")
text = text.replace("assert.equal(catalog.TALISMANS.length, 66);", "assert.equal(catalog.TALISMANS.length, 90);", 1)
text = text.replace('assert.equal(new Set(catalog.TALISMANS.map(row => row.id)).size, 66);', 'assert.equal(new Set(catalog.TALISMANS.map(row => row.id)).size, 90);', 1)
text = text.replace("assert.equal(direct.length, 26);", "assert.equal(direct.length, 36);", 1)
extra = """
test("玄阶目录与设计稿边界", () => {
    assert.equal(catalog.TALISMANS.filter(row => row.id.startsWith("X")).length, 24);
    const quiet = {
        player: { base: { hp: 500, atk: 18, armor: 0, speed: 0, spirit: 0 }, hp: 500, freezeAttack: true },
        enemy: { templateId: "M001", base: { hp: 2000, atk: 0, armor: 0, speed: 0, spirit: 0 }, hp: 2000, freezeAttack: true },
        autoEnemy: false,
    };
    const thunder = runUntil({
        ...quiet,
        player: { ...quiet.player, slots: slots(["X001"]) },
        commands: [{ at: 0, type: "cast", slot: 0 }],
    }, 2);
    const bolts = thunder.events.filter(event => event.sourceId === "X001" && event.note === "spell");
    assert.equal(bolts.length, 5);
    assert.deepEqual(bolts.map(event => event.life), [40, 12, 12, 12, 12]);
    assert.equal(currentStats(thunder, thunder.enemy).armor, 0);

    const full = runUntil({
        ...quiet,
        player: { ...quiet.player, hp: 500, slots: slots(["X010"]) },
        commands: [{ at: 0, type: "cast", slot: 0 }],
    }, 0);
    assert.equal(full.player.slots[0].count, 0);
    assert.equal(full.player.shields.find(row => row.sourceId === "X010").amount, 60);
    assert.equal(full.events.find(event => event.sourceId === "X010" && event.note === "治疗").heal, 0);

    const hone = runUntil({
        ...quiet,
        player: { ...quiet.player, freezeAttack: false, slots: slots(["X004"]) },
        commands: [{ at: 0, type: "cast", slot: 0 }],
    }, 4);
    const swings = hone.events.filter(event => event.note === "attack" && event.from === "player");
    assert.equal(swings.length, 1);
    assert.equal(swings[0].raw, 36);
    assert.equal(hone.player.hone.charges, 2);
    assert.equal(hone.player.hone.pierce, 0.5);

    const high = runUntil({
        ...quiet,
        player: { ...quiet.player, slots: slots(["X022"]) },
        enemy: { ...quiet.enemy, base: { hp: 1000, atk: 0, armor: 0, speed: 0, spirit: 0 }, hp: 1000 },
        commands: [{ at: 0, type: "cast", slot: 0 }],
    }, 2);
    const highHits = high.events.filter(event => event.sourceId === "X022" && event.note === "spell");
    assert.deepEqual(highHits.map(event => event.life), [52, 32]);

    const low = runUntil({
        ...quiet,
        player: { ...quiet.player, slots: slots(["X022"]) },
        enemy: { ...quiet.enemy, base: { hp: 1000, atk: 0, armor: 0, speed: 0, spirit: 0 }, hp: 400 },
        commands: [{ at: 0, type: "cast", slot: 0 }],
    }, 2);
    const lowHits = low.events.filter(event => event.sourceId === "X022" && event.note === "spell");
    assert.deepEqual(lowHits.map(event => event.life), [52, 56]);

    const shell = runUntil({
        ...quiet,
        player: { ...quiet.player, hp: 200, slots: slots(["X007"]) },
        commands: [{ at: 0, type: "cast", slot: 0 }],
        scheduled: [{ step: 0, sourceId: "重击", from: "enemy", to: "player", raw: 100, kind: "spell", direct: true }],
    }, 0);
    assert.equal(shell.player.hp, 210);
    assert.equal(shell.events.find(event => event.sourceId === "X007" && event.note === "治疗").heal, 35);
    assert.equal(shell.player.cocoon, null);
});
"""
needle = 'console.log(`实时战斗内核：${passed} 项通过`);'
if needle not in text:
    raise SystemExit("log missing")
if "玄阶目录与设计稿边界" not in text:
    text = text.replace(needle, extra + needle, 1)
p.write_text(text, encoding="utf-8", newline="\n")
print("realm test ok", text.count("TALISMANS.length, 90"), text.count("direct.length, 36"))

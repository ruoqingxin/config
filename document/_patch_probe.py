from pathlib import Path
p = Path(r"E:\NowChange\ItemChangeWorld\src\script\module\skillBattle\realm\RealmEngine.ts")
text = p.read_text(encoding="utf-8")
old = """        raw += consumeEdge(state, attacker);
        raw += consumeDrum(state, attacker);
        if (attacker.emberArmed && state.stepIndex <= attacker.emberUntil) { raw += 10; attacker.emberArmed = false; reveal(attacker, \"WT08\"); }"""
print("found edge", old in text)
print("--- snippet ---")
idx = text.find("raw += consumeEdge")
print(repr(text[idx:idx+500]))

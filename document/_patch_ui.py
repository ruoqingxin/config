# -*- coding: utf-8 -*-
from pathlib import Path

p = Path(r"E:\NowChange\ItemChangeWorld\src\script\module\skillBattle\controller\RealmCombatTestController.ts")
text = p.read_text(encoding="utf-8")
anchor = '        if (def.kind === "banner") return `${this.number(def.duration ?? 0)} 秒内接下来 ${def.ticks ?? 0} 张攻伐符基础伤害提高 ${this.number((def.ratio ?? 0) * 100)}%`;\n        return `${def.role}符`;'
insert = r'''        if (def.kind === "banner") return `${this.number(def.duration ?? 0)} 秒内接下来 ${def.ticks ?? 0} 张攻伐符基础伤害提高 ${this.number((def.ratio ?? 0) * 100)}%`;
        if (def.kind === "thunder") return `先削甲 ${this.number(def.shred ?? 0)}，持续 ${this.number(def.duration ?? 0)} 秒，再按减甲后的护甲结算五雷共 ${this.number((def.amount ?? 0) + (def.alt ?? 0) * (def.ticks ?? 0))}`;
        if (def.kind === "parry") return `${this.number(def.duration ?? 0)} 秒内下一次直接攻击减伤 ${this.number((def.ratio ?? 0) * 100)}%，最多 ${this.number(def.cap ?? 0)}，成功后反击 ${this.number(def.amount ?? 0)}`;
        if (def.kind === "hone") return `${this.number(def.duration ?? 0)} 秒内前 ${def.ticks ?? 0} 次普攻各加 ${this.number(def.amount ?? 0)}，并忽略 ${this.number((def.pierce ?? 0) * 100)}% 护甲`;
        if (def.kind === "poisonStrike") return `造成 ${this.number(def.amount ?? 0)}，每秒 ${this.number(def.alt ?? 0)} 毒伤共 ${def.ticks ?? 0} 次，物攻降低 ${this.number(def.cap ?? 0)}，持续 ${this.number(def.duration ?? 0)} 秒`;
        if (def.kind === "bloom") return `立即回复 ${this.number(def.amount ?? 0)}。${this.number(def.duration ?? 0)} 秒内首次普攻命中再回复 ${this.number(def.alt ?? 0)}，并追加 ${this.number(def.cap ?? 0)} 伤害`;
        if (def.kind === "cocoon") return `获得 ${this.number(def.amount ?? 0)} 点护盾，持续 ${this.number(def.duration ?? 0)} 秒。该层被打破且仍然存活时回复 ${this.number(def.alt ?? 0)}`;
        if (def.kind === "wither") return `敌速度降低 ${this.number(def.cap ?? 0)}，持续 ${this.number(def.duration ?? 0)} 秒。立即回复 ${this.number(def.amount ?? 0)}，再每秒回复 ${this.number(def.alt ?? 0)} 共 ${def.ticks ?? 0} 次`;
        if (def.kind === "frost") return `造成 ${this.number(def.amount ?? 0)}，敌速度降低 ${this.number(def.cap ?? 0)}，持续 ${this.number(def.duration ?? 0)} 秒`;
        if (def.kind === "tide") return `回复 ${this.number(def.amount ?? 0)} 并获得 ${this.number(def.alt ?? 0)} 点护盾，持续 ${this.number(def.duration ?? 0)} 秒。满血可用`;
        if (def.kind === "clepsydra") return `自身进度增加 ${this.number((def.amount ?? 0) * 100)} 个百分点，敌普攻暂停 ${this.second(def.duration ?? 0)} 秒`;
        if (def.kind === "wash") return `清除最多 ${def.ticks ?? 0} 项普通减益，再回复 ${this.number(def.amount ?? 0)}`;
        if (def.kind === "brand") return `造成 ${this.number(def.amount ?? 0)}，每秒灼烧 ${this.number(def.alt ?? 0)} 共 ${def.ticks ?? 0} 次`;
        if (def.kind === "melt") return `造成 ${this.number(def.amount ?? 0)}。${this.number(def.duration ?? 0)} 秒内敌接下来 ${def.ticks ?? 0} 次普攻物攻降低 ${this.number((def.shred ?? 0) * 100)}%`;
        if (def.kind === "beacon") return `速度提高 ${this.number(def.amount ?? 0)}，持续 ${this.number(def.duration ?? 0)} 秒。期间首次普攻命中施加每秒 ${this.number(def.alt ?? 0)} 的灼烧，共 ${def.ticks ?? 0} 次`;
        if (def.kind === "emberDash") return `造成 ${this.number(def.amount ?? 0)}，${this.second(def.delay ?? 0)} 秒后再造成 ${this.number(def.alt ?? 0)}，并推进自身 ${this.number((def.shred ?? 0) * 100)} 个百分点`;
        if (def.kind === "quake") return `造成 ${this.number(def.amount ?? 0)}，敌普攻进度回退 ${this.number((def.shred ?? 0) * 100)} 个百分点`;
        if (def.kind === "rampart") return `获得 ${this.number(def.amount ?? 0)} 点护盾，持续 ${this.number(def.duration ?? 0)} 秒，并提高护甲 ${this.number(def.alt ?? 0)}，持续 ${this.number(def.delay ?? 0)} 秒`;
        if (def.kind === "plummet") return `敌物攻降低 ${this.number(def.amount ?? 0)}、速度降低 ${this.number(def.alt ?? 0)}，均持续 ${this.number(def.duration ?? 0)} 秒，两项可分别净化`;
        if (def.kind === "stake") return `获得 ${this.number(def.amount ?? 0)} 点护盾，持续 ${this.number(def.duration ?? 0)} 秒。${this.number(def.delay ?? 0)} 秒内前 ${def.ticks ?? 0} 次直接攻击各抵 ${this.number(def.alt ?? 0)}，每次成功抵挡推进 ${this.number((def.shred ?? 0) * 100)} 个百分点`;
        if (def.kind === "mirror") return `驱散最多 ${def.ticks ?? 0} 项普通增益，再造成 ${this.number(def.amount ?? 0)}`;
        if (def.kind === "verdict") return `造成 ${this.number(def.amount ?? 0)}。${this.number(def.delay ?? 0)} 秒后再造成 ${this.number(def.alt ?? 0)}；若此时敌生命不高于 ${this.number((def.shred ?? 0) * 100)}%，改为先削盾 ${this.number(def.pierce ?? 0)} 再造成 ${this.number(def.ratio ?? 0)}`;
        if (def.kind === "stepStar") return `灵性提高 ${this.number(def.amount ?? 0)}，持续 ${this.number(def.duration ?? 0)} 秒，再推进自身 ${this.number((def.shred ?? 0) * 100)} 个百分点`;
        if (def.kind === "ward") return `清除全部普通毒火，再获得 ${this.number(def.amount ?? 0)} 点护盾，持续 ${this.number(def.duration ?? 0)} 秒`;
        return `${def.role}符`;'''
if anchor not in text:
    raise SystemExit("describe anchor missing")
text = text.replace(anchor, insert, 1)

old_short = '''            case "banner":
                return `两张攻符增伤 ${n((def.ratio ?? 0) * 100)}%`;
            default:'''
new_short = r'''            case "banner":
                return `两张攻符增伤 ${n((def.ratio ?? 0) * 100)}%`;
            case "thunder":
                return `削甲${n(def.shred ?? 0)}，五雷${n((def.amount ?? 0) + (def.alt ?? 0) * (def.ticks ?? 0))}`;
            case "parry":
                return `挡一击，反击${n(def.amount ?? 0)}`;
            case "hone":
                return `${def.ticks ?? 0}击加${n(def.amount ?? 0)}穿甲`;
            case "poisonStrike":
                return `毒击共${n((def.amount ?? 0) + (def.alt ?? 0) * (def.ticks ?? 0))}，降攻${n(def.cap ?? 0)}`;
            case "bloom":
                return `回${n(def.amount ?? 0)}，命中再回${n(def.alt ?? 0)}`;
            case "cocoon":
                return `盾${n(def.amount ?? 0)}，破盾回${n(def.alt ?? 0)}`;
            case "wither":
                return `降速${n(def.cap ?? 0)}，回共${n((def.amount ?? 0) + (def.alt ?? 0) * (def.ticks ?? 0))}`;
            case "frost":
                return `伤${n(def.amount ?? 0)}，降速${n(def.cap ?? 0)}`;
            case "tide":
                return `回${n(def.amount ?? 0)}，盾${n(def.alt ?? 0)}`;
            case "clepsydra":
                return `自进${n((def.amount ?? 0) * 100)}，敌停${this.second(def.duration ?? 0)}秒`;
            case "wash":
                return `解${def.ticks ?? 0}项，回${n(def.amount ?? 0)}`;
            case "brand":
                return `直伤${n(def.amount ?? 0)}，灼烧${n((def.alt ?? 0) * (def.ticks ?? 0))}`;
            case "melt":
                return `伤${n(def.amount ?? 0)}，弱敌${def.ticks ?? 0}击`;
            case "beacon":
                return `提速${n(def.amount ?? 0)}，点火${n((def.alt ?? 0) * (def.ticks ?? 0))}`;
            case "emberDash":
                return `两击${n((def.amount ?? 0) + (def.alt ?? 0))}，自进${n((def.shred ?? 0) * 100)}`;
            case "quake":
                return `伤${n(def.amount ?? 0)}，敌退${n((def.shred ?? 0) * 100)}`;
            case "rampart":
                return `盾${n(def.amount ?? 0)}，护甲加${n(def.alt ?? 0)}`;
            case "plummet":
                return `降攻${n(def.amount ?? 0)}，降速${n(def.alt ?? 0)}`;
            case "stake":
                return `盾${n(def.amount ?? 0)}，挡${def.ticks ?? 0}击催攻`;
            case "mirror":
                return `驱${def.ticks ?? 0}项，伤${n(def.amount ?? 0)}`;
            case "verdict":
                return `两击${n((def.amount ?? 0) + (def.alt ?? 0))}，残血${n((def.amount ?? 0) + (def.ratio ?? 0))}`;
            case "stepStar":
                return `灵性加${n(def.amount ?? 0)}，自进${n((def.shred ?? 0) * 100)}`;
            case "ward":
                return `清毒火，盾${n(def.amount ?? 0)}`;
            default:'''
if old_short not in text:
    raise SystemExit("short anchor missing")
text = text.replace(old_short, new_short, 1)

old_preview = '''    /** 按正式普攻公式预览下一击的原伤，不消耗锐锋、藏锋、战鼓、锁兵和余烬，也不揭晓特性。 */'''
new_preview = '''    /** 按正式普攻公式预览下一击的原伤，不消耗锐锋、藏锋、战鼓、锁兵、余烬、砺刃和并蒂，也不揭晓特性。 */'''
if old_preview not in text:
    raise SystemExit("preview comment missing")
text = text.replace(old_preview, new_preview, 1)

old_raw = '''        let raw = atk + this.previewEdge(attacker) + this.previewDrum(attacker);
        let pierce = 0;'''
new_raw = '''        let raw = atk + this.previewEdge(attacker) + this.previewDrum(attacker);
        let pierce = 0;
        const hone = attacker.hone;
        if (hone && this.state.stepIndex <= hone.until && hone.charges > 0) {
            raw += hone.bonus;
            pierce = Math.max(pierce, hone.pierce);
        }
        const bloom = attacker.bloom;
        if (bloom && !bloom.used && this.state.stepIndex <= bloom.until) raw += bloom.bonus;'''
if old_raw not in text:
    raise SystemExit("preview raw missing")
text = text.replace(old_raw, new_raw, 1)

old_pierce = '''        if (attacker.traits.includes("WT07")) pierce = 0.2;'''
new_pierce = '''        if (attacker.traits.includes("WT07")) pierce = Math.max(pierce, 0.2);'''
if old_pierce not in text:
    raise SystemExit("preview pierce missing")
text = text.replace(old_pierce, new_pierce, 1)

old_life = '''            if (hit.kind !== "dot" && hit.direct && rock && defender.rock) {
                damage -= Math.min(damage * defender.rock.ratio, defender.rock.cap);
                rock = false;
            }
            damage = Math.max(0, damage);'''
new_life = '''            if (hit.kind !== "dot" && hit.direct && rock && defender.rock) {
                damage -= Math.min(damage * defender.rock.ratio, defender.rock.cap);
                rock = false;
            }
            if (hit.kind !== "dot" && hit.direct && damage > 0 && parry) {
                damage -= Math.min(damage, damage * parry.ratio, parry.cap);
                parry = null;
            }
            if (hit.kind !== "dot" && hit.direct && damage > 0 && stake && stake.charges > 0) {
                damage -= Math.min(damage, stake.amount);
                stake = { ...stake, charges: stake.charges - 1 };
            }
            damage = Math.max(0, damage);'''
if old_life not in text:
    raise SystemExit("preview life missing")
text = text.replace(old_life, new_life, 1)

old_locals = '''        let shield = defender.shields.reduce((sum, row) => sum + Math.max(0, row.amount), 0);
        let hp = Math.max(0, defender.hp);
        let rock = !!(defender.rock && this.state.stepIndex <= defender.rock.untilStep);'''
new_locals = '''        let shield = defender.shields.reduce((sum, row) => sum + Math.max(0, row.amount), 0);
        let hp = Math.max(0, defender.hp);
        let rock = !!(defender.rock && this.state.stepIndex <= defender.rock.untilStep);
        let parry = defender.parry && this.state.stepIndex <= defender.parry.until ? defender.parry : null;
        let stake = defender.stake && this.state.stepIndex <= defender.stake.until && defender.stake.charges > 0 ? defender.stake : null;'''
if old_locals not in text:
    raise SystemExit("preview locals missing")
text = text.replace(old_locals, new_locals, 1)

p.write_text(text, encoding="utf-8", newline="\n")
print("controller ok")

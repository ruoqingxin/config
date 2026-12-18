import sys
from copy import copy
from openpyxl import load_workbook

sys.stdout.reconfigure(encoding="utf-8")

# 编号、行为码、名称、五行、职能、直接攻击、结算行为、主值、条件值、延迟、跳数、时长、属性、自损、穿甲、削盾、比例、上限
ROWS = [
    (67, "X001", "五雷符", 1, 1, 1, "thunder", 40, 12, 0.5, 4, 8, 3, 0, 0, 15, 0, 0),
    (68, "X002", "断罡符", 1, 1, 1, "shred", 74, 0, 0, 0, 0, 0, 0, 0, 70, 0, 0),
    (69, "X003", "反戈符", 1, 3, 0, "parry", 40, 0, 0, 0, 6, 0, 0, 0, 0, 0.75, 80),
    (70, "X004", "砺刃符", 1, 4, 0, "hone", 18, 0, 0, 3, 8, 0, 0, 0.5, 0, 0, 0),
    (71, "X005", "腐藤符", 2, 1, 1, "poisonStrike", 30, 12, 0, 5, 8, 2, 0, 0, 0, 0, 10),
    (72, "X006", "并蒂符", 2, 2, 0, "bloom", 60, 35, 0, 0, 8, 0, 0, 0, 0, 0, 20),
    (73, "X007", "蚕衣符", 2, 3, 0, "cocoon", 75, 35, 0, 0, 8, 0, 0, 0, 0, 0, 0),
    (74, "X008", "枯荣符", 2, 5, 0, "wither", 30, 10, 0, 6, 8, 4, 0, 0, 0, 0, 4),
    (75, "X009", "霜降符", 3, 1, 1, "frost", 72, 0, 0, 0, 8, 4, 0, 0, 0, 0, 4),
    (76, "X010", "回澜符", 3, 2, 0, "tide", 55, 60, 0, 0, 6, 0, 0, 0, 0, 0, 0),
    (77, "X011", "凝漏符", 3, 7, 0, "clepsydra", 0.7, 0, 0, 0, 1.5, 0, 0, 0, 0, 0, 0),
    (78, "X012", "洗髓符", 3, 2, 0, "wash", 80, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0),
    (79, "X013", "烙心符", 4, 1, 1, "brand", 46, 10, 0, 4, 0, 0, 0, 0, 0, 0, 0),
    (80, "X014", "熔兵符", 4, 1, 1, "melt", 72, 0, 0, 2, 8, 0, 0, 0, 0.6, 0),
    (81, "X015", "烽燧符", 4, 4, 0, "beacon", 5, 14, 0, 4, 8, 4, 0, 0, 0, 0, 0),
    (82, "X016", "飞烬符", 4, 1, 1, "emberDash", 44, 34, 1.5, 0, 0, 0, 0, 0, 0.6, 0),
    (83, "X017", "震地符", 5, 1, 1, "quake", 72, 0, 0, 0, 0, 0, 0, 0, 0.6, 0),
    (84, "X018", "垒壁符", 5, 3, 0, "rampart", 70, 18, 10, 0, 8, 3, 0, 0, 0, 0, 0),
    (85, "X019", "坠铅符", 5, 5, 0, "plummet", 12, 4, 0, 0, 8, 0, 0, 0, 0, 0, 0),
    (86, "X020", "伏桩符", 5, 3, 0, "stake", 45, 25, 8, 3, 6, 0, 0, 0, 0.2, 0),
    (87, "X021", "照妖符", 6, 1, 1, "mirror", 74, 0, 0, 2, 0, 0, 0, 0, 0, 0, 0),
    (88, "X022", "判官符", 6, 1, 1, "verdict", 52, 32, 2, 0, 0, 0, 0, 35, 0.4, 56),
    (89, "X023", "步罡符", 6, 4, 0, "stepStar", 12, 0, 0, 0, 8, 5, 0, 0, 0.75, 0),
    (90, "X024", "辟邪符", 6, 6, 0, "ward", 80, 0, 0, 0, 8, 0, 0, 0, 0, 0, 0),
]


def paint(ws, row, template):
    for col in range(1, ws.max_column + 1):
        src = ws.cell(template, col)
        dst = ws.cell(row, col)
        if src.has_style:
            dst.font = copy(src.font)
            dst.border = copy(src.border)
            dst.fill = copy(src.fill)
            dst.number_format = src.number_format
            dst.alignment = copy(src.alignment)
            dst.protection = copy(src.protection)


def main():
    skill_book = load_workbook(r"E:\NowChange\config\Datas\技能配置表.xlsx")
    talisman = skill_book["realm_talisman"]
    if talisman.cell(talisman.max_row, 2).value != 66:
        raise SystemExit("符箓末行不是 66：%s" % talisman.cell(talisman.max_row, 2).value)
    template = talisman.max_row
    for row in ROWS:
        talisman.append([None, row[0], row[2], row[1], row[2], *row[3:]])
        paint(talisman, talisman.max_row, template)
    skill_book.save(r"E:\NowChange\config\Datas\技能配置表.xlsx")

    item_book = load_workbook(r"E:\NowChange\config\Datas\物品配置表.xlsx")
    item = item_book["item"]
    if item.cell(item.max_row, 2).value != 1966:
        raise SystemExit("物品末行不是 1966：%s" % item.cell(item.max_row, 2).value)
    changed = 0
    for row_index in range(5, item.max_row + 1):
        item_id = item.cell(row_index, 2).value
        if isinstance(item_id, int) and 1937 <= item_id <= 1966:
            item.cell(row_index, 12).value = 2
            changed += 1
    if changed != 30:
        raise SystemExit("灵阶品质更新数量异常：%s" % changed)
    item_template = item.max_row
    for offset, row in enumerate(ROWS):
        item_id = 1967 + offset
        icon = "ui/texture/skillBattle/realm/talisman/%s.png" % row[1]
        item.append([None, item_id, row[2], 13, 2, 2, 0, 0, 0, 1, icon, 3, 1, 10, 1])
        paint(item, item.max_row, item_template)
    item_book.save(r"E:\NowChange\config\Datas\物品配置表.xlsx")

    market_book = load_workbook(r"E:\NowChange\config\Datas\坊市配置表.xlsx")
    market = market_book["market_goods"]
    if market.cell(market.max_row, 2).value != 258:
        raise SystemExit("商品末行不是 258：%s" % market.cell(market.max_row, 2).value)
    market_template = market.max_row
    for offset, row in enumerate(ROWS):
        market.append([None, 259 + offset, 1967 + offset, row[2], 0, 1, 1])
        paint(market, market.max_row, market_template)
    market_book.save(r"E:\NowChange\config\Datas\坊市配置表.xlsx")
    print("rows", len(ROWS), "spirit quality", changed)


if __name__ == "__main__":
    main()

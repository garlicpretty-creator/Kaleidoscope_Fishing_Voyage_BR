"""Fish Offal and Fish Scales get more uses (2026-12-10: the two by-products most fish give, with the fewest uses).

  python tools/gen_offal_scales.py        then: python tools/glyphs.py sync, python tools/build.py build

Fish Offal (from 53 catches on the Fish Cleaning Board; before this: bait, trap bait, pond feed, no recipe)
  furnace / smoker / campfire    1 Fish Offal -> 1 Fish Meal (dried, as Fish Bones already are)
  Stockpot                        Fish Offal Soup: 2 Fish Offal, Fish Roe, Red Chili (a bowl)
  composter                       raises the level (chance 0.5)
Fish Scales (from 30 catches; before this: only Fish Scale Jelly)
  crafting                        3 Fish Scales -> 1 Bone Meal
  crafting                        4 Fish Scales -> 1 Slime Ball (boiled down to fish glue)
  composter                       raises the level (chance 0.3)
  Ranching                        a calcium feed (needs Ranching's feed_1_1), like Dried Shrimp
Safe to run again.
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import content as c
from PIL import Image

NS = c.NS + ':'
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data', 'icon_src_1_5')


def compostable(key, chance):
    path = os.path.join(c.BP, 'items', f'{key}.json')
    j = c.read_json(path)
    j['minecraft:item']['components']['minecraft:compostable'] = {'composting_chance': chance}
    c.write_json(path, j)


def mechanics(key, en, tw, cn):
    g = c.data('GUIDEBOOK_JSON')
    for e in g['entries']:
        if e['id'] == NS + key:
            e['mechanicsByLocale'] = {'en_US': [en], 'zh_TW': [tw], 'zh_CN': [cn]}
            e['mechanics'] = [en]
            e.setdefault('recipes', [])
    c.save('GUIDEBOOK_JSON', g)


def add_guide_recipes(key, recipes):
    g = c.data('GUIDEBOOK_JSON')
    for e in g['entries']:
        if e['id'] == NS + key:
            have = {(r['method'], r['result']) for r in e.get('recipes', [])}
            e['recipes'] = e.get('recipes', []) + [r for r in recipes if (r['method'], r['result']) not in have]
    c.save('GUIDEBOOK_JSON', g)


def icon_for_soup():
    """The soup's icon from its Retro Diffusion picture, finished as the other 1.5 generated icons."""
    import icons_1_5 as ic
    im = ic.hard(Image.open(os.path.join(SRC, 'fish_offal_soup.png')).convert('RGBA'))
    ic.write('fish_offal_soup', ic.outline(ic.margin(im)))


def main():
    # ---- Fish Offal
    c.recipe_file('furnace', 'fish_meal_from_offal', {'format_version': '1.20.10', 'minecraft:recipe_furnace': {
        'description': {'identifier': NS + 'fish_meal_from_offal'}, 'tags': ['furnace', 'smoker', 'campfire', 'soul_campfire'],
        'input': NS + 'fish_offal', 'output': NS + 'fish_meal'}})
    c.dish('fish_offal_soup', ('Fish Offal Soup', '魚雜湯', '鱼杂汤'), 7, 0.6,
           [('stockpot', ['fish_offal', 'fish_offal', 'fish_roe', 'kaleidoscope_cookery:red_chili'], None)], bowl=True,
           after='fish_scale_jelly',
           text=('Spicy soup of fish offal and roe: nothing of the fish goes to waste.', '魚雜和魚卵煮成的辣湯，一條魚什麼都不浪費。',
                 '鱼杂和鱼卵煮成的辣汤，一条鱼什么都不浪费。'))
    heat = c.data('HERBAL_HEAT')
    heat[NS + 'fish_offal_soup'] = 15
    c.save('HERBAL_HEAT', heat)
    icon_for_soup()
    compostable('fish_offal', 0.5)
    mechanics('fish_offal',
              'From the Fish Cleaning Board. Good bait: keep it in your inventory while fishing, or put it in a Shrimp Trap; pond feed (1 meal). Dry one in a furnace, smoker or campfire for Fish Meal; two make Fish Offal Soup in the Stockpot; it also goes in a composter.',
              '魚案板剖腹得到。很好的餌：釣魚時放在背包，或放進蝦籠；也是魚池飼料（1 餐）。放進熔爐、煙燻爐或營火烘乾成魚粉；兩份可以在湯鍋煮魚雜湯；也能丟進堆肥桶。',
              '鱼案板剖腹得到。很好的饵：钓鱼时放在背包，或放进虾笼；也是鱼池饲料（1 餐）。放进熔炉、烟熏炉或营火烘干成鱼粉；两份可以在汤锅煮鱼杂汤；也能丢进堆肥桶。')
    add_guide_recipes('fish_offal', [{'method': 'Furnace', 'ingredients': [NS + 'fish_offal'], 'count': 1, 'time': 0, 'result': NS + 'fish_meal'}])
    c.guide_used_by('fish_offal', 'fish_offal_soup')
    # ---- Fish Scales
    c.recipe_file('crafting', 'bone_meal_from_fish_scales', {'format_version': '1.20.10', 'minecraft:recipe_shapeless': {
        'description': {'identifier': NS + 'bone_meal_from_fish_scales'}, 'tags': ['crafting_table'],
        'ingredients': [{'item': NS + 'fish_scales'}] * 3, 'result': {'item': 'minecraft:bone_meal', 'count': 1},
        'unlock': [{'item': NS + 'fish_scales'}]}})
    c.recipe_file('crafting', 'slime_ball_from_fish_scales', {'format_version': '1.20.10', 'minecraft:recipe_shapeless': {
        'description': {'identifier': NS + 'slime_ball_from_fish_scales'}, 'tags': ['crafting_table'],
        'ingredients': [{'item': NS + 'fish_scales'}] * 4, 'result': {'item': 'minecraft:slime_ball', 'count': 1},
        'unlock': [{'item': NS + 'fish_scales'}]}})
    c.guide_name('minecraft:bone_meal', 'Bone Meal', '骨粉', '骨粉')
    c.guide_name('minecraft:slime_ball', 'Slimeball', '史萊姆球', '粘液球')
    compostable('fish_scales', 0.3)
    mechanics('fish_scales',
              'From the Fish Cleaning Board. Simmer 3 in the Stockpot to make Fish Scale Jelly. Three make Bone Meal; four boil down to fish glue, a Slimeball. It also goes in a composter, and Kaleidoscope Ranching takes it as a calcium feed.',
              '魚案板去鱗得到。3 份放進湯鍋熬成魚鱗凍。3 份可以做成骨粉；4 份熬成魚鱗膠，就是史萊姆球。也能丟進堆肥桶；森羅物語：樂牧把它當補鈣飼料。',
              '鱼案板去鳞得到。3 份放进汤锅熬成鱼鳞冻。3 份可以做成骨粉；4 份熬成鱼鳞胶，就是粘液球。也能丢进堆肥桶；森罗物语：乐牧把它当补钙饲料。')
    add_guide_recipes('fish_scales', [
        {'method': 'Crafting Table', 'ingredients': [NS + 'fish_scales'] * 3, 'count': 1, 'time': 0, 'result': 'minecraft:bone_meal'},
        {'method': 'Crafting Table', 'ingredients': [NS + 'fish_scales'] * 4, 'count': 1, 'time': 0, 'result': 'minecraft:slime_ball'}])
    feeds = c.data('RANCHING_FEEDS')
    if not any(f['item'] == NS + 'fish_scales' for f in feeds):
        feeds.append({'item': NS + 'fish_scales', 'kind': 'calcium', 'units': 1, 'needs': 'feed_1_1'})
    c.save('RANCHING_FEEDS', feeds)
    print('Fish Offal and Fish Scales: new uses written')


if __name__ == '__main__':
    main()

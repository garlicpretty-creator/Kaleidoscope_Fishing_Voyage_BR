<p align="center">
  <img src="docs/banner.png" alt="Kaleidoscope Fishing Voyage" width="640">
</p>

# 森羅物語：漁歌 / Kaleidoscope Cookery: Fishing Voyage

森羅物語：廚房（基岩版移植）的非官方釣魚與海鮮附屬包。
An unofficial fishing and seafood add-on for the Bedrock Edition port of Kaleidoscope Cookery.

**目前版本 / Latest：1.5.0** · [下載 / Download](../../releases/latest) · [更新紀錄 / Changelog](CHANGELOG.md) · [1.5.0 更新公告 / Release notes](RELEASE_NOTES_v1.5.0.md)

> **版本號說明**：漁歌固定使用 **1.5.0**，之後的更新都合併在 1.5.0 裡，不再升版號。現在的 1.5.0 包含以前發布過的 1.6.0～1.8.1 全部內容。Minecraft 會把同版號的包當成已安裝，**每次更新都要先刪掉舊的漁歌再匯入**。
> **Version**: Fishing Voyage stays at **1.5.0**; every update is merged into it (it already holds everything once released as 1.6.0–1.8.1). Minecraft treats a pack with the same version as installed, so **remove the old Fishing Voyage before importing each update**.

> **需要 / Requires:** 森羅物語：廚房（Kaleidoscope Cookery，基岩版移植，作者 Loyallay）1.6.1 以上。
> 本附屬包不修改森羅物語的任何檔案，只透過它公開的 Script Event API 註冊配方和手帳頁面。

## 內容

- **釣魚**：大魚上鉤時的收線小遊戲，竹、漁歌、熔岩、末影四種釣竿，可自由搭配鉤、線、浮標和餌。雷雨魚群、月相魚汛、潮汐與天象（流星雨、極光之夜）都會影響漁況。坐船釣魚有加成，釣魚小船有魚艙、漁燈和拖網。
- **漁獲**：60 種，分布在 18 種水域：淡水、海水、紅樹林、河口、洞穴、冰下、蘑菇島、櫻花樹林、深暗之域、下界、末地。另有四條傳說魚：河伯鯰、藍鰭皇鮪、冰湖主、熔岩龍鯉。
- **加工**：
  - 魚案板：魚、蝦、蟹、水母、整隻魷魚各有刀法，每一刀外觀都會變；蹲下拿刀點一次，整條切完並接著切背包裡的同種魚（最多 8 條）。
  - 殺魚台：放上一整組同種同尺寸的魚和一把刀，每秒自動處理一條，成品送進下方的箱子。
  - 曬魚架、長曬架（掛 9 個）、竹匾（小魚乾、蝦米）、魚露甕（魚露、蝦醬）、木盆（蛤蜊吐沙、孵化）、曬鹽盤。
  - 蝦籠、曬魚架會把成品放進旁邊或下方的箱子；曬鹽盤旁邊有靜止的水源會自己補水。
  - 魚雜可以烘成魚粉、煮魚雜湯；魚鱗可以做骨粉、史萊姆球；兩者都能堆肥。
- **料理與宴席**：湯、粥、飯、麵、清蒸、煎烤、炸物、壽司，共 103 道料理登錄在森羅廚房的鍋具與圖鑑（其中 7 道要裝森羅物語：豐收）；另有鮪魚大體、生魚片船、龍鯉石板燒等 16 種可放置的宴席。
- **養殖**：自己挖的魚池（餵食、成長、繁殖，用撈網撈起要的那一條）、會長大的牡蠣床與紫菜礁。
- **裝飾**：魚缸、熔岩魚缸、可換缸底的大魚缸、潮汐鐘、漁燈、錨、漁獲木箱、玻璃浮球、漁網牆飾、魚乾串、魚拓等。
- **自然生成**：海灘有碼頭、漁屋、牡蠣床與紫菜礁，河邊與紅樹林沼澤有漁屋，末地外圍（離中心 1000 格以外）有一座小泉。碼頭最稀少。
- **生物**：鸕鶿（可馴服，會潛水幫你抓魚）、鷺鷥、海鷗、漁販（每天加倍收購兩種魚，還會下訂單，交魚時翻木牌、點頭）。魚骨可以馴狼，漁歌的魚可以馴貓。
- **無字的漁港**：除了收線小遊戲和手帳，畫面上不顯示文字。拒絕操作分成缺東西、還沒好、滿了、這裡不行四種聲音與粒子；物品說明只留符號（尺寸 ◆、紀錄 ★、養殖 ✿）。碼頭、海灘、小船、漁燈都有自己的環境音，工作站有閒置動畫。
- **漁歌手帳**：依水域分頁的圖鑑、食譜、潮汐與天象；設定頁可調收線小遊戲，管理員可以關掉工作站的閒置動畫。
- **光影**：支援 Vibrant Visuals / RTX 材質。
- **給其他附屬包的 API**：註冊餌、漁獲、漁販價格、魚池飼料、魚案板、魚缸；事件廣播與查詢；和森羅物語：草本、樂牧、豐收，以及煙火（Grilling）自動握手。

## Features

- **Fishing**: a reeling minigame for big catches; four rods (bamboo, voyage, lava, ender) with interchangeable hooks, lines, bobbers and baits. Storm schools, moon-phase runs, tides and sky events (meteor showers, aurora nights) change what bites. Fishing from a boat helps; the Fishing Skiff has a hold, a lantern and a trawl.
- **Catches**: 60 species across 18 waters (freshwater, sea, mangrove, estuary, cave, under ice, mushroom island, cherry grove, Deep Dark, Nether, End), plus four legendary fish.
- **Processing**: the fish cleaning board (fish, shrimp, crab, jellyfish and squid, each cut shown; crouch with a knife to clean a whole fish and the next ones), the gutting table (cleans a stack on its own), drying rack and long drying rack, bamboo tray, fish sauce jar, wooden tub and salt pan; traps and racks empty into a chest. Fish offal dries into fish meal and makes a soup; fish scales make bone meal and slimeballs.
- **Dishes and feasts**: 103 dishes registered with Cookery's stations and guidebook (7 of them need Kaleidoscope Harvest), and 16 placeable feasts.
- **Farming**: fish ponds (feeding, growth, breeding, a hand net to pick a fish), growing oyster beds and laver rocks.
- **Decor**: fish tanks, lava tank, large tanks with three bottoms, tide clocks, lanterns, anchor, catch crate, glass floats, net walls, fish prints and more.
- **World generation**: beaches get piers, fishing huts, oyster beds and laver rocks; rivers and mangrove swamps get fishing huts; the outer End (beyond 1000 blocks from the centre) gets a small spring. Piers are the rarest.
- **Mobs**: cormorant (tameable, dives and fishes for you), heron, seagull and the fish merchant (pays double for two fish each day, places orders).
- **A harbour without text**: apart from the reeling minigame and the journal nothing on screen is text; refusals have four sounds, item lore keeps only symbols; ambient harbour sounds and idle station animations.
- **Angler's journal**: catch log by water, recipes, tides and the night sky, settings.
- **Shaders**: Vibrant Visuals / RTX materials.
- **Add-on API**: register baits, catches, merchant prices, pond feed, board and tank entries; event broadcasts and queries; handshakes with Kaleidoscope Herbal, Ranching and Harvest, and with Grilling.

## 安裝 / Installation

1. 先安裝森羅物語：廚房 1.6.1 以上。 / Install Kaleidoscope Cookery 1.6.1 or newer first.
2. 從 [Releases](../../releases/latest) 下載 `.mcaddon`，點兩下匯入 Minecraft。 / Download the `.mcaddon` from [Releases](../../releases/latest) and open it.
3. 在世界設定中同時啟用森羅物語與漁歌的行為包、資源包。 / Enable both add-ons' behaviour and resource packs in the world settings.
4. **更新時先刪舊包**：漁歌一直是 1.5.0，新版和舊版的版本號相同，先到「設定 → 儲存」刪掉舊的漁歌（行為包與資源包），再匯入新版，並先備份世界。 / **Updating**: every build is 1.5.0, so remove the old Fishing Voyage (both packs) before importing the new one, and back up your world.
5. **很久以前的測試版**：腳本註解裡的 `v1.5.5`、`v1.6.3` 這類字樣，是更早流傳過的測試版，和現在的 1.5.0 無關；玩過那些測試版的世界不要直接換。 / **Old test builds**: the `v1.5.5`, `v1.6.3` notes in script comments belong to much older test builds, unrelated to today's 1.5.0.

不想玩收線小遊戲，可以輸入 `/scriptevent kaleidoscope_fishing:minigame off`。
To turn the reeling minigame off: `/scriptevent kaleidoscope_fishing:minigame off`.

## 給其他附屬包 / For add-on authors

其他附屬包可以用 Script Event 和漁歌溝通：註冊餌、漁獲、價格、飼料、魚案板與魚缸，聽事件、查資料。 / Other add-ons talk to Fishing Voyage through script events: register baits, catches, prices, feed, board and tank entries, hear events and query data.

| 事件 / Event | 方向 / Direction | 用途 / Purpose |
|---|---|---|
| `kaleidoscope_fishing:api_ready` | 漁歌 → 你 | 載入後送出，回報版本與能力 / sent after load, with version and capabilities |
| `kaleidoscope_fishing:api_ping` | 你 → 漁歌 | 請漁歌再送一次 `api_ready` / asks for `api_ready` again |
| `kaleidoscope_fishing:register_bait` | 你 → 漁歌 | `{"api":1,"source":"<ns>","baits":[{"id":"<item>","biteFactor":0.7}]}` |
| `kaleidoscope_fishing:register_catch` | 你 → 漁歌 | `{"api":1,"source":"<ns>","catches":[{"id":"<item>","w":6,"waters":["river"],"size":[20,60]}]}` |
| `kaleidoscope_fishing:register_price`、`register_pond_feed`、`register_board`、`register_tank` | 你 → 漁歌 | 漁販價格、魚池飼料、魚案板、魚缸與魚池 |
| `kaleidoscope_fishing:evt` | 漁歌 → 你 | 釣到、切完、賣出、交齊訂單、潮汐、天象、魚池 |
| `kaleidoscope_fishing:state_request`、`record_request`、`catalog_request` | 你 → 漁歌 | 漁況、釣魚紀錄、漁獲與餌的清單 |

- 只能註冊自己命名空間的物品；每次載入世界，收到 `api_ready` 之後要重新註冊。 / Register only items of your own namespace, again on every world load after `api_ready`.
- 完整的介面文件：[`docs/API.md`](docs/API.md)。 / Full reference: [`docs/API.md`](docs/API.md).
- 開發紀錄 / Development notes：企劃書 [`docs/PLAN_1.5.0.md`](docs/PLAN_1.5.0.md)、[`docs/PLAN_1.6.0.md`](docs/PLAN_1.6.0.md)（無字的漁港）；遊戲內檢測表 [`docs/TEST_CHECKLIST_1.5.md`](docs/TEST_CHECKLIST_1.5.md)、[`docs/TEST_CHECKLIST_1.6.md`](docs/TEST_CHECKLIST_1.6.md)；更新公告 [`RELEASE_NOTES_v1.5.0.md`](RELEASE_NOTES_v1.5.0.md)、[`RELEASE_NOTES_v1.6.0.md`](RELEASE_NOTES_v1.6.0.md)。文件裡的 1.6.0、1.7、1.8 是重新編號前的名稱，現在都在 1.5.0 裡。
- 帶 `kaleidoscope_cookery:kitchen_knife` 標籤的刀都能在魚案板使用。 / Any knife tagged `kaleidoscope_cookery:kitchen_knife` works on the fish cleaning board.

## 從原始碼打包 / Building from source

需要 Python 3 與 Pillow；跑腳本測試另外需要 Node.js 22.15 以上。
Requires Python 3 and Pillow; the script tests also need Node.js 22.15+.

```
python tools/build.py pack    # 產生 ../Kaleidoscope_Fishing_Voyage_v<版本>.mcaddon
python tools/run_tests.py     # 跑全部離線測試
```

- 遊戲資料表在 `tools/data/*.json`，改完用 `python tools/build.py build` 重新產生 `scripts/data/generated.js`。
- 圖示字元：對照在 `tools/data/GLYPHS.json`，`build.py build` 會用 `tools/glyphs.py` 一起產生資源包的 `font/glyph_E1.png`～`glyph_E3.png` 與 `scripts/data/glyphs.js`；`python tools/glyphs.py list` 列出還是暫代圖形（等美術）的字元。
- 同一份原始碼打包出來的 `.mcaddon` 每次都完全相同。

### 測試 / Tests

`python tools/run_tests.py` 依序執行下面十項，全部通過才會回傳 0：

| 項目 | 檢查內容 |
|---|---|
| `build.py check` | `generated.js` 和 `tools/data` 一致；也檢查字元表 `font/glyph_*.png` 與 `glyphs.js` 和 `tools/data/GLYPHS.json` 一致 |
| `validate.py` | 交叉檢查所有 ID 引用。目前固定有 42 項「問題」是誤報（配方和地物規則的 ID 不是物品 ID、森羅物語自己的 ID），列在 `tools/tests/validate_baseline.txt`；只有出現新的項目才算失敗 |
| `check_notext.py` | 無字檢查：收線小遊戲和手帳以外，腳本、實體不能在畫面上顯示文字（actionbar、聊天訊息、指令、表單、物品說明、互動按鈕）。還沒改完的地方列在檔案裡的「已知例外」，改完就要刪掉那一行 |
| `check_models.py` | 3D 模型結構。有 10 個模型借用森羅物語的幾何，要把 `Kaleidoscope-Cookery-*.mcaddon` 放在本資料夾的上一層才會一起驗證，否則會註明「未驗證」 |
| `tests/test_pack.py` | JSON、manifest、物品 icon、光影材質、創造模式選單、方塊放置設定、生怪蛋、世界結構 |
| `tests/test_scripts.mjs` | 用模擬的遊戲環境載入全部腳本，測試自訂元件註冊、給其他附屬包的 API、傳說魚條件、新魚種、天象、魚池、拖網、圖示字元、魚雜與魚鱗的用途 |
| `tests/test_play.mjs`、`test_play_fishing.mjs`、`test_play_world.mjs` | 在有狀態的模擬世界（`tools/tests/sim`）裡重播玩家操作：工作站、從拋竿到上鉤的釣魚流程、宴席、魚缸、魚販、海鷗、鸕鶿、挖蛤、圖鑑、森羅物語連動、天象、牡蠣床、魚池、木盆孵化、釣魚小船、外部的魚 |
| `tests/burnt_tea.test.mjs` | 送給煙火（Grilling）等 burnt-tea-dev 附加包的清單：產生方式、內容是否過期 |

這些測試只能證明檔案和程式邏輯沒問題，不能取代進遊戲實際遊玩。
These tests only prove that the files and the script logic hang together; they do not replace play-testing.

### icon 工具 / Icon tools

`tools/ai2pixel.py`、`tools/touchup_*.py`、`tools/review_sheet.py` 是製作物品 icon 用的工具，只在作者的工作環境能直接使用：

- 它們讀寫本倉庫上一層的 `icon_ai_input/`、`icon_preview/` 資料夾（不在倉庫裡）。
- 對照圖使用 Windows 的微軟正黑體（`C:\Windows\Fonts\msjh.ttc`）。

打包和測試都不需要這些工具。

## 授權 / License

- 美術素材（貼圖、模型、音效、文字）：[CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/)
- 腳本（`scripts/`）：BSD 3-Clause

詳見 `LICENSE.txt` 與 `CREDITS.txt`。

本專案與 Kaleidoscope Official Production Team、Loyallay、Mojang Studios、Microsoft 無關，也未獲其背書。
Not affiliated with or endorsed by the Kaleidoscope Official Production Team, Loyallay, Mojang Studios or Microsoft.

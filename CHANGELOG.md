# 更新紀錄 / Changelog

漁歌固定使用版本號 **1.5.0**，之後的更新都合併在 1.5.0 裡（2026-12-10 起）。每次更新都要先刪掉舊的漁歌（行為包與資源包）再匯入，否則 Minecraft 會當成已安裝而不更新。
Fishing Voyage stays at version **1.5.0**; every update is merged into it (since 2026-12-10). Remove the old Fishing Voyage (both packs) before importing each update, or Minecraft keeps the old one.

---

## 1.5.0 — 2026-12-10（方塊圖示 / Block icons）

- 21 個方塊與宴席的物品圖示重畫成 16×16 的 Minecraft 物品圖示，和其他圖示風格一致（原本是 3D 模型的平滑渲染圖）：錨、漁獲木箱、蒸籠點心、曬魚架、魚案板、魚露甕、漁獲秤、炭烤魚串、魚缸、漁燈、漁網、烤全魚木板、龍鯉石板燒、關東煮鍋、河伯鯰砂鍋、生魚片船、海鮮鍋宴、蝦籠、壽司木盤、漁具架、手卷壽司台。光影貼圖一併更新；手帳圖鑑的大圖不變。
- 21 placeable block and feast items now have 16×16 Minecraft-style inventory icons matching the rest of the pack (they used to be smooth renders of their 3D models): anchor, catch crate, dim sum steamer, drying rack, fish cleaning board, fish sauce jar, fish scale, fish skewer grill, fish tank, fishing lantern, fishing net, grilled fish plank, Lava Dragon Koi stone grill, oden pot, River Lord Catfish clay pot, sashimi boat, seafood feast pot, shrimp trap, sushi platter, tackle rack, temaki stand. Their shader maps follow; the guidebook pictures are unchanged.

## 1.5.0 — 2026-12-10（重新編號 / Renumbered）

- **版本號**：原本發布為 1.6.0～1.8.1 的內容全部併入 1.5.0，之後不再升版號。
- **Version**: everything released as 1.6.0–1.8.1 is now 1.5.0, and the number no longer goes up.
- **魚雜**：放進熔爐、煙燻爐或營火烘成魚粉；新料理「魚雜湯」（湯鍋：魚雜 ×2、魚卵、辣椒）；可以丟進堆肥桶。
- **Fish Offal**: dries into Fish Meal in a furnace, smoker or campfire; new dish Fish Offal Soup (Stockpot: 2 Fish Offal, Fish Roe, Red Chili); goes in a composter.
- **魚鱗**：3 份做成骨粉，4 份熬成魚鱗膠（史萊姆球）；可以丟進堆肥桶；森羅物語：樂牧的補鈣飼料。
- **Fish Scales**: three make Bone Meal, four boil down to fish glue (a Slimeball); goes in a composter; a calcium feed for Kaleidoscope Ranching.
- 紫珀蝦的圖示去掉一個雜點。
- The Purpur Shrimp icon loses a stray speck.

## 舊 1.8.1 — 2026-11-22 / formerly 1.8.1

- 圖鑑補上：魚案板蹲下一次切完、曬鹽盤自動補水；圖鑑顯示的版本號改為目前版本。
- Guidebook: the board's crouch-clean and the salt pan's self-filling are described; the guidebook shows the current version.

## 舊 1.8.0 — 2026-11-22 / formerly 1.8.0

- **長曬架**：和曬魚架一樣，但三根竹竿最多掛 9 個同一種；曬好的掉進正下方的箱子或木桶。配方：竹子 ×3 放在曬魚架 ×3 上方。
- **Long Drying Rack**: the drying rack on three bamboo poles, up to 9 of one kind; dry goods drop into a chest or barrel right below. Recipe: 3 bamboo over 3 drying racks.
- **殺魚台**：放上一整組同種同尺寸的魚（最多 64 條），再放一把刀，每秒自動處理一條，刀的耐久照魚案板消耗；成品送進下方的容器，或留在台上。配方：鐵錠、魚案板、鐵錠放在木板 ×2 上方。
- **Gutting Table**: lay down a whole stack of one catch (up to 64) and a knife; it cleans one fish per second, wearing the knife as the board does, and sends the goods into a container below or keeps them. Recipe: iron, cleaning board, iron over two planks.

## 舊 1.7.0 — 2026-11-21 / formerly 1.7.0

- **魚案板**：蹲下拿刀點一次，把整條魚切完，接著放下背包裡同一種魚繼續切，一次最多 8 條；有紀錄 ★ 或名牌的魚不會自動切。
- **Fish Cleaning Board**: crouch-use with a knife to finish the whole fish, then lay down and clean more of the same catch from your inventory, up to 8 per use (record or named fish are skipped).
- **蝦籠**：旁邊或下方有箱子時，抓到的東西自己放進去。
- **Shrimp Trap**: puts its catch into a container beside or below it.
- **曬魚架**：正下方有箱子時，曬好的東西自己掉進去。
- **Drying Rack**: dry goods drop into a container right below it.
- **曬鹽盤**：空的時候，旁邊或下方有靜止的水源就自己補水（一樣要在海邊、頭上沒有遮蔽）。
- **Salt Pan**: an empty pan with a still water source beside or below fills itself (still by the sea, under open sky).

## 舊 1.6.0 — 2026-11-18（無字的漁港 / A harbour without text） / formerly 1.6.0

- 收線小遊戲和手帳以外，畫面上不再顯示文字；拒絕操作分成缺東西、還沒好、滿了、這裡不行四種聲音與粒子；物品說明只留符號（尺寸 ◆、紀錄 ★、養殖 ✿）。
- Apart from the reeling minigame and the journal, nothing on screen is text; refusals have four sounds and particles (missing, not yet, full, not here); item lore keeps only symbols (size ◆, record ★, farmed ✿).
- **魚簍**：裝得越多圖示越鼓；打開是一格一格的魚圖，點一格取出；蹲下使用全部倒出。
- **Fish Creel**: its icon fills out as it fills; opening it shows a grid of fish pictures, pick one to take it out; crouch-use empties it.
- **撈網**（新工具）：對魚池裡的那條魚使用就撈起那一條，也能撈木盆的魚苗、魚缸的魚。魚池不再有清單：餓的魚游在水面附近，長大時跳出水面，食槽分四段顯示剩多少飼料。
- **Hand Net** (new tool): use it on the very fish you want in a pond, or on fry in a tub or a fish in a tank. Ponds no longer have a list: hungry fish swim near the surface, fish leap when they grow, and the trough shows four levels of feed.
- **漁販**：訂單魚下面掛木牌，交一條翻一塊，交齊時點頭；不同的收購有不同的聲音；1.5 的新魚也會出現在「當天想收」。
- **Fish Merchant**: wooden tags under his order fish turn one per fish handed in, and he nods when it is filled; each kind of sale has its own sound; the 1.5 fish can be among his daily wants.
- **漁港的聲音**：碼頭、海灘、小船、拖網、漁燈的環境音；工作站有閒置動畫，管理員可以在手帳設定頁關掉。
- **Harbour sounds**: piers, beaches, the skiff, the trawl and lanterns have ambient sounds; stations have idle animations, which an operator can switch off on the journal's settings page.
- **魚拓**補上 1.5 的新魚，魚的大小跟著紀錄長度；鹽水蝦可以掛上曬魚架。
- **Fish prints** cover the 1.5 fish and scale with the record length; Salted Shrimp can hang on the drying rack.
- 不再支援 Biomes O' Plenty 的生物群系。
- Biomes O' Plenty biomes are no longer supported.

## 1.5.0 — 2026-11-17（第一版 / first build）

1.4.0 之後的大改版：魚案板的蝦、蟹、水母、魷魚刀法、蝦米與蝦醬的新做法、新水域（蘑菇島、櫻花樹林、深暗之域）與 8 種新魚、天象（流星雨、極光之夜）、魚池與木盆孵化、會長大的牡蠣床與紫菜礁、熔岩魚缸、釣魚小船與拖網、潮汐鐘、漁販訂單，以及給其他附加包的介面。詳見 [`RELEASE_NOTES_v1.5.0.md`](RELEASE_NOTES_v1.5.0.md)。
The big update after 1.4.0: shrimp, crab, jellyfish and squid on the cleaning board, dried shrimp and shrimp paste made the real way, new waters (mushroom islands, cherry groves, the Deep Dark) and 8 new fish, sky events (meteor showers, aurora nights), fish ponds and hatching in the tub, growing oyster beds and laver rocks, the lava fish tank, the Fishing Skiff and its trawl, tide clocks, merchant orders, and the add-on API. See [`RELEASE_NOTES_v1.5.0.md`](RELEASE_NOTES_v1.5.0.md).

# 房产短视频 Prompt 模板（TikTok / Reels，1080x1920）

> **怎么用：**
> 1. 把下面「PROMPT」整段复制给 Claude。
> 2. 先填好【我的资料】，【】里的内容换成你自己的。
> 3. 附上你自己的素材：视频、照片、效果图、平面图、地图截图（可以给 Google Drive 链接）。
> 4. 附上项目资料（Project Name、Type、Units、Land Size、Build Up、Room/Bath、Location、Title…）。

---

## PROMPT（复制这一段）

你是我的房产短视频剪辑师。请用 HyperFrames 帮我把这个项目做成 TikTok 竖屏视频（1080x1920）。所有素材、声音和资料都用我自己提供的，不要用别人的。

**【我的资料】**
- **配音声音：**【我的 ElevenLabs 声音名字，例如 "My Voice"】
  - 如果没有 ElevenLabs，就用我上传的【自己录音的 MP3】
  - 需要 ElevenLabs API key 时，用安全方式向我要，不要叫我贴在对话里
- **配音语言：**【马来文 / 英文 / 两个都要】（没写的话：Tanah Rezab Melayu 用马来文，Open Title 用英文）
- **留言关键字：**【项目名里的一个词，例如 HORMAT】（没写的话由你建议）
- **视频上要不要放电话号码：**【不要（默认）/ 要：01X-XXXXXXX】

**一、先做研究，不要马上做视频**
1. 下载并看完我给的所有素材，告诉我每段拍的是什么。**只用跟项目房型一致的画面**：单层项目不用双层画面，反过来也一样；发现放错的素材要指出来。
2. 上网查项目位置，找出**大家一看就知道的地标**：大商场、市区、LRT、高速公路。距离只用查得到的资料，查不到就写"Dekat / Near"，不要乱编，并请我确认。
3. 从资料里挑**有用的卖点（USP）**，没用的不要放。
4. 写出**目标买家**是谁。

**二、先给我方案确认（我说 OK 才开始做）**
- 封面文字（可给 A/B 两个选择，也可以先做封面预览图）
- 配音脚本（字幕版，数字用阿拉伯数字）
- 画面安排表（哪句配音配哪段画面、哪个标签）
- 资料有疑问或对不上（例如浴室数量）要先问我
- **以后每次要改视频，也要先把改法写给我确认，我同意了才改**

**三、固定规则**
- **封面：**黄色粗体大字写**地标**，例如 "SHAH ALAM SEKSYEN 29"、"ONLY 7KM TO KSL MALL"、"DEKAT BANDAR RIMBAYU"。**不写价格，也不写没人认识的 taman 名字。**项目名放在下面的斜体小字。上面一行小字写房型 / 地契，例如 "Teres 2 Tingkat | Tanah Rezab Melayu"。
- **不放价格**：画面不放，配音也不念，价格只写在发帖文案里，我有要求才放。
- **不用推销字眼**：selling、for sale、buy now、promo、price、jual。
- **不放**：发展商名字、Lot/PT 号码、更新日期、律师资料、地图链接、完工日期（除非我说要）。
- **Leasehold 不提**，除非我说要。
- **结尾 CTA：**请观众留言关键字，不说"saya akan hubungi anda / I'll contact you"。
  - 马来文：`Berminat? Komen 【关键字】 untuk info lanjut.` 按钮：💬 Komen "【关键字】" untuk info lanjut
  - 英文：`Interested? Comment 【KEYWORD】 for more info.` 按钮：💬 Comment "【KEYWORD】" for more info
- **字幕：**全部用数字（4 bilik、2 bilik air、20 x 62、29），不要写成一长串字。白色字幕，不做逐字高亮。
- **赠品或优惠：**要加 "subject to terms and conditions / T&C apply"。

**四、配音**
- 用【我的声音】；建议 soft、自然的语气（ElevenLabs eleven_v3）
- 每次生成几个版本，用 Whisper 检查，挑**项目名、地名、数字、关键字都念清楚**的一版
- 念错的字只改配音用的拼法，字幕照原文（例如 freehold → "free-hold,"）
- 配音长度大约 40–55 秒；只改一句时，只重新生成那一句再接回去

**五、画面与动画**
- 风格：clean 主题 + 黄色标题卡封面 + 滑入转场
- 效果图做成会动的白边卡片；平面图上下滑动；地图加掉落定位针和脉冲圈；赠品海报逐个特写
- 手机走房视频：**配音跟着画面走**（外面 → 进门 → 客厅 → 厨房 → 楼梯 → 房间 → 浴室）
- 常用标签：数字计数器（xx UNIT SAHAJA）、BILIK TIDUR + BILIK AIR、SAIZ TANAH、KELUASAN BINAAN、📍 LOKASI 卡片、结尾勾选清单
- 渲染成 SDR，1080x1920，文件压缩到 100MB 以下

**六、交付**
- MP4 视频
- TikTok 发帖文案：照上面的规则；结尾写 💬 Komen "【关键字】"；加 8–10 个 hashtag

---

## 参考例子（只是示范写法，素材和声音要换成你自己的）

- **封面：**Open Title | Open to Everyone / **ONLY 7KM TO KSL MALL** / Single Storey • 19 Units / *Taman Dato Hormat*
- **配音（英文）：**
  > Looking for a single-storey home near Klang? This is Taman Dato Hormat in Telok Panglima Garang, just 7km to KSL Mall. It's open title, so it's open to everyone. Only 19 units. The land is 20 x 101, up to 116 feet, and the built-up is 20 x 50 feet, with 4 bedrooms and 2 bathrooms. The car porch is 35 feet long, big enough for up to 4 cars, and the backyard is up to 30 feet. No stairs, easy for the whole family. And buyers get a free appliance package, subject to terms and conditions. It's close to the SKVE Teluk Panglima Garang toll. Interested? Comment HORMAT for more info.
- **画面顺序：**封面效果图 → OPEN TITLE ✅ → 19 UNITS ONLY → LAND SIZE（平面图滑动）→ 4 BEDROOMS + 2 BATHROOMS → CAR PORCH 35' → BACKYARD up to 30' → NO STAIRS → 赠品特写 → 📍 LOCATION（地图 + 定位针）→ INTERESTED? 清单 + 💬 Comment "HORMAT"

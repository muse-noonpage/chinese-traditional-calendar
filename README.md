# 中国传统节日·习俗（订阅日历）

中国特色综合节日日历，2027–2046 年，每个节日都带介绍（来历、习俗、寓意，尾牙、填仓节等民俗节日也有说明）。全天日程、无提醒。订阅后自动同步更新，不想要了取消订阅即可一键清除。

## 目录结构（300年）

每种日历一个目录，覆盖 1877–2177 年（过去150年+未来150年）。每个目录里 `current.ics` 是对外订阅地址（不带日期，覆盖当前时段、以后自动滚动切换，链接不变），其余 `年份-年份.ics` 是分段文件，按需订阅一段即可，不要全订。根目录旧链接继续保留可用。

| 日历 | 对外订阅地址（点开订阅） | current 覆盖 | 分段 |
|---|---|---|---|
| 中国传统节日·习俗 | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/festival/current.ics` | 2020–2069 | 每50年 |
| 针灸·子午流注 | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/acupuncture/current.ics` | 2027–2036 | 每20年 |
| 灵龟八法 | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/linggui/current.ics` | 2027–2031 | 每5年 |
| 天文·月相星象 | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/astronomy/current.ics` | 2027–2036 | 每50年 |
| 黄历·宜忌 | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/huangli/current.ics` | 2027–2036 | 每20年 |
| 佛历·节日斋日 | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/buddhist/current.ics` | 2027–2036 | 每50年 |
| 道历·节日斋日 | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/taoist/current.ics` | 2027–2036 | 每50年 |
| 经络·时辰养生 | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/meridian/current.ics` | 每日重复至2177 | — |
| 星座·行星逆行 | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/retrograde/current.ics` | 2027–2036 | 每50年 |

手动粘贴订阅时把 `webcals://` 换成 `https://`。分段文件由仓库内自动任务生成（scripts/gen300），current 到期前滚动切换到下一时段。

## 长期链接（推荐，不带年份）

- webcals://muse-noonpage.github.io/chinese-traditional-calendar/calendar-current.ics
- 手动订阅粘贴 https 版：https://muse-noonpage.github.io/chinese-traditional-calendar/calendar-current.ics

当前覆盖 2020–2069 年综合版（8579 条）。以后会滚动切换到下一段，**链接不变，订阅不用改**，分享时发这个链接最省事。

## 两个版本

### 综合版（推荐，要全的选这个）

3463 条，包含：

- **中国传统节日**：腊八、**北方小年（腊月廿三）**、**南方小年（腊月廿四）**、除夕、春节、人日、元宵、龙抬头、寒食、上巳、端午、七夕、中元、中秋、重阳、寒衣、下元
- **民俗节日**：尾牙、接神、谷日、顺星、天穿、填仓、中和、春社/秋社、分龙、会龙、天贶、观莲、五谷母、财神、地藏、天灸、十成等
- **二十四节气**（附交节时刻，初候合并在节气备注里）+ **七十二候**物候（二候、三候单独标注）
- **数九与三伏**：含三伏贴（初伏/中伏/末伏）、三九贴（一九/二九/三九）贴敷时点提示
- **数九与三伏**：一九至九九、初伏/中伏/末伏首日
- **中国公历节日**：元旦、妇女节、植树节、劳动节、青年节、母亲节、儿童节、父亲节、建党节、建军节、教师节、国庆节等
- **中国纪念日**：警察节、航天日、防灾减灾日、旅游日、香港/澳门回归纪念日、航海日、全民健身日、医师节、抗战胜利纪念日、烈士纪念日、农民丰收节、消防日、记者节、国家宪法日、国家公祭日等
- **法定放假与调休**：连续假期连成一条横条（如「春节假期（休）」跨整个假期），调休上班单独标注「班（春节调休）」；含已公布年份，以国务院公布为准，每年公布后自动更新

订阅链接（点开直接订阅）：

- webcals://muse-noonpage.github.io/chinese-traditional-calendar/calendar.ics
- 手动订阅粘贴 https 版：https://muse-noonpage.github.io/chinese-traditional-calendar/calendar.ics（备用 CDN：https://cdn.jsdelivr.net/gh/muse-noonpage/chinese-traditional-calendar@main/calendar.ics）

### 精选版（只要传统节日+节气+数九）

1060 条：传统节日（含南北方小年）、二十四节气、数九与三伏。

- webcals://muse-noonpage.github.io/chinese-traditional-calendar/calendar-lite.ics
- 手动订阅粘贴 https 版：https://muse-noonpage.github.io/chinese-traditional-calendar/calendar-lite.ics

## 订阅方法

- **iPhone / iPad / Mac**：点开上面的 webcal 链接，系统弹出订阅确认，点订阅即可。没反应的话手动加：日历 App →「日历」→ 添加日历 → 添加订阅日历，粘贴链接（webcal:// 可换成 https://），账户选 iCloud。
- **Google 日历**：设置 → 添加日历 → 通过网址，粘贴 https 版链接。
- **Outlook**：添加日历 → 从 Internet 订阅，粘贴 https 版链接。
- 也可以直接下载 .ics 文件手动导入（导入前建议先新建一个专用日历，方便以后整体删除）。

## 去重说明

同日重复已合并：节气与初候合并为一条（初候写在备注），节日与法定放假合并为「春节（休）」这类一条，秋分与农民丰收节合并。订阅会自动刷新到去重版，无需重新订阅。若与系统自带的中国节假日日历重复显示，在日历列表里取消勾选其中一个即可。

## 说明

- 全天日程、默认无提醒，不会打扰；嫌提醒吵可在日历列表点订阅右侧 ⓘ 关闭「日程提醒」
- 覆盖 2027-01-01 至 2046-12-31；法定放假调休只含已公布年份
- 每日农历日期建议在系统设置里开启「其他历法 → 农历」显示，不占日程
- 日期数据基于开源历法库 lunar-javascript 的公开日历数据整理致谢
- 自由分享使用

## 1970–2270 综合版分段订阅（每 50 年一段）

301 年综合版共 50860 条，做成单个文件约 14MB，手机订阅加载会慢，所以按每 50 年分段，每段约 8100–8600 条、约 2MB。**按需订阅一段即可，不要六段全订**（全订等于单个大文件）。日常用订 2020–2069 这一段就够。

| 年份 | 条数 | 订阅链接 |
| --- | --- | --- |
| 1970–2019 | 8604 | webcals://muse-noonpage.github.io/chinese-traditional-calendar/calendar-1970-2019.ics |
| 2020–2069 | 8579 | webcals://muse-noonpage.github.io/chinese-traditional-calendar/calendar-2020-2069.ics |
| 2070–2119 | 8376 | webcals://muse-noonpage.github.io/chinese-traditional-calendar/calendar-2070-2119.ics |
| 2120–2169 | 8379 | webcals://muse-noonpage.github.io/chinese-traditional-calendar/calendar-2120-2169.ics |
| 2170–2219 | 8371 | webcals://muse-noonpage.github.io/chinese-traditional-calendar/calendar-2170-2219.ics |
| 2220–2270 | 8551 | webcals://muse-noonpage.github.io/chinese-traditional-calendar/calendar-2220-2270.ics |

手动订阅时把 `webcals://` 换成 `https://` 粘贴即可。注意不要用 `webcal://`（少一个 s），iOS 会提示不安全的链接。

长范围说明：

- 传统节日、民俗、节气、七十二候、数九三伏按历法推算至 2270 年；远期日期为天文推算值，实际历法以届时公布为准
- 公历节日与纪念日按现行日期推算至全范围，部分纪念日设立较晚，历史年份仅供参考
- 法定放假与调休只含已公布年份（2001–2027），在 1970–2019 与 2020–2069 两段内

## 针灸日历（传统理论推算，供参考学习，不替代就医）

### 针灸·子午流注（每日一条，2027–2036，3653 条）

子午流注纳甲法：每日干支、值日经脉，备注列逐日按时开穴时辰表（徐凤《针灸大全》定穴歌）。

- 点开订阅：`webcals://muse-noonpage.github.io/chinese-traditional-calendar/acupuncture.ics`
- 手动粘贴：`https://muse-noonpage.github.io/chinese-traditional-calendar/acupuncture.ics`

### 灵龟八法（每时辰一条，2027–2029，13152 条）

灵龟八法按时开穴：每个时辰一条带时间的事件，标题为当时所开八脉交会穴，备注含推算与配穴。北京时间。

- 点开订阅：`webcals://muse-noonpage.github.io/chinese-traditional-calendar/linggui.ics`
- 手动粘贴：`https://muse-noonpage.github.io/chinese-traditional-calendar/linggui.ics`

## 更多独立日历

| 日历 | 内容 | 条数 | 订阅链接 |
|---|---|---|---|
| 天文·月相星象 | 月相、日食月食、流星雨极大期（2027–2030） | 250 | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/astronomy.ics` |
| 黄历·宜忌 | 每日建除、黄黑道、宜忌、冲煞、纳音、二十八宿（2027–2036） | 3653 | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/huangli.ics` |
| 佛历·节日斋日 | 佛教节日纪念日与六斋日（2027–2046） | 4313 | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/buddhist.ics` |
| 道历·节日斋日 | 道教三元五腊、八节、诸神圣诞与六斋日（2027–2046） | 3592 | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/taoist.ics` |
| 经络·时辰养生 | 子午流注纳子法十二时辰经络当令，每日重复 | 12（每日重复） | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/meridian.ics` |
| 星座·行星逆行 | 水金火木土逆行起止与所在星座（2027–2030） | 24 | `webcals://muse-noonpage.github.io/chinese-traditional-calendar/retrograde.ics` |

手动粘贴订阅时把 `webcals://` 换成 `https://`。黄历、佛道、经络、星座类为传统文化推算，供参考，不替代就医与专业意见。

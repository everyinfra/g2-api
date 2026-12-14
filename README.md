# G2 API

[English](#english) · [中文](#中文)

## English

This repo reads public G2 data with Python or curl. You can search software products by keyword and read a product's profile, user reviews, and alternatives. You need one EveryInfra API key. You do not need a G2 account or cookie. The same API also works as an MCP tool in Claude and Cursor. Billing is per call: these 4 capabilities cost $1.39 per 1,000 calls (about $0.0014 per call). Failed calls and empty results are not charged. The EveryInfra G2 API has 7 capabilities, all listed on the platform page: <https://everyinfra.com/en/g2-api?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=en_intro>

### Quick start

```bash
git clone https://github.com/everyinfra/g2-api.git
cd g2-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<your API key>
python main.py search slack --out products.csv
python main.py product https://www.g2.com/products/slack/reviews --out product.json
python main.py reviews https://www.g2.com/products/slack/reviews --out reviews.csv
python main.py alternatives https://www.g2.com/products/slack/reviews --out alternatives.csv
```

- Without `--out`, the command prints the first 3 rows as JSON. With `--out`, it saves a .csv or .json file. The CSV has a BOM, so Excel opens it without garbled text.
- Register at everyinfra.com, then create the API key in the console. Steps: <https://everyinfra.com/en/docs?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=en_quickstart#quickstart>

### curl

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"g2","action":"search","params":{"keyword":"slack"}}'
```

All capabilities use the same URL. Change `action` and `params` to call another one. Examples for `profile`, `reviews`, and `alternatives` are in [examples/curl.sh](examples/curl.sh).

### Claude and Cursor (MCP)

The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. EveryInfra runs the server, so you install no local program.

Claude Code:

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor and other clients that read `mcp.json` ([examples/mcp.json](examples/mcp.json)):

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Custom connectors in Claude on the web and desktop, and ChatGPT, accept only a URL. Enter <https://api.everyinfra.com/mcp/all>, sign in to EveryInfra when asked, and allow access. You do not need to enter a key. Full steps: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=en_mcp>

### Price

| `action` | Per 1,000 calls |
|---|---|
| `search` | $1.39 |
| `profile` | $1.39 |
| `reviews` | $1.39 |
| `alternatives` | $1.39 |

- Billing is per call, about $0.0014 each. Failed calls, empty results, parameter errors, and authentication failures are not charged.
- A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=en_pricing>
- Prices for the other 3 G2 capabilities are on the platform page: <https://everyinfra.com/en/g2-api?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=en_pricing>

### Fields

These are the fields that the 4 capabilities returned in our test. Each meaning is the first sentence of the field's entry in the API documentation. The link under each table has the full text.

#### `search` (keyword search)

| Field | Meaning |
|---|---|
| `product_name` | Product name. |
| `url` | Link to the record on the platform. |
| `reviews_url` | Link to the review list page. |
| `description` | Summary or description, usually shorter than text. |
| `vendor_name` | Vendor name. |
| `vendor_url` | The vendor's page on G2. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `rank` | Rank within its category. |
| `image_url` | Image link. |
| `categories` | List of categories the product belongs to. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/g2-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=en_fields_search>

#### `profile` (profile or object details)

| Field | Meaning |
|---|---|
| `slug` | URL slug of this entry. |
| `name` | Name of the object itself, for account, product and business capabilities. |
| `description` | Summary or description, usually shorter than text. |
| `url` | Link to the record on the platform. |
| `reviews_url` | Link to the review list page. |
| `alternatives_url` | Link to the alternatives comparison page. |
| `vendor_name` | Vendor name. |
| `vendor_url` | The vendor's page on G2. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `pricing_tiers` | Plan tiers and their prices. |
| `features_text` | Feature description. |
| `image_urls` | Array of image links in the platform's display order; absent when there are no images. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/g2-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=en_fields_profile>

#### `reviews` (reviews)

| Field | Meaning |
|---|---|
| `record_type` | Record type. |
| `product_slug` | URL slug of the product on G2. |
| `url` | Link to the record on the platform. |
| `aggregate_rating` | Overall rating of the product, on a 5-point scale, on the summary record (reviews). |
| `total_reviews` | Total number of reviews. |
| `top_pros` | Most mentioned pros. |
| `top_cons` | Most mentioned cons. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `id` | The record's unique ID on the platform. |
| `title` | Title. null when the platform has no titles (for example text-only posts). |
| `text` | Body text with HTML removed, returned in full and never cut short (on a few platforms the list results themselves carry only an excerpt; the platform's field notes say so). |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `author_name` | Author's display name. |
| `author_job_title` | Job title of the reviewer. |
| `author_business_size` | Size of the reviewer's company. |
| `posted_at` | Publish time in ISO 8601, UTC (for example 2026-08-07T12:34:56+00:00). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |
| `responses` | The vendor's responses to the review. |

All parameters and fields: <https://everyinfra.com/en/g2-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=en_fields_reviews>

#### `alternatives` (alternatives)

| Field | Meaning |
|---|---|
| `name` | Name of the object itself, for account, product and business capabilities. |
| `slug` | URL slug of this entry. |
| `url` | Link to the record on the platform. |
| `description` | Summary or description, usually shorter than text. |
| `vendor_name` | Vendor name. |
| `rating` | Rating. **The scale varies by platform**: rating_scale on the same row gives the maximum (usually 5; Booking, Douban, iQIYI and NAVER use 10). |
| `review_count` | Number of reviews, for product and business capabilities. null means not disclosed, not 0. |
| `rank` | Rank within its category. |
| `source_product_slug` | Slug of the source product that started the comparison (used when looking up competitors). |
| `image_url` | Image link. |
| `platform` | Source platform identifier, the same as platform in the request (for example xiaohongshu, tiktok). |
| `rating_scale` | Maximum of rating in the same row: 5 for five-star scales, 10 for ten-point scales. |

All parameters and fields: <https://everyinfra.com/en/g2-api/alternatives?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=en_fields_alternatives>

### FAQ

**Do I need a G2 account or cookie to call the API?**

No. Send the `Authorization: Bearer` header with your API key. The request body holds `platform`, `action`, and the capability parameters. You do not scan a QR code, keep a login session, or open a browser.

**How much does it cost? Are failed calls charged? Is there a free allowance?**

Billing is per call, from $1.39 per 1,000 calls. Failed calls, empty results, parameter errors, and authentication failures are not charged. A new account gets a $1 trial allowance, valid for 24 hours. No credit card is needed. How to claim it: <https://everyinfra.com/en/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=en_faq>

**Can I connect the G2 API to Claude or Cursor?**

Yes. The remote MCP URL is <https://api.everyinfra.com/mcp>. Add the `Authorization: Bearer` header with your API key. You install no local program. Setup for Claude, Cursor, ChatGPT, and Claude Code: <https://everyinfra.com/en/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=en_faq>.

**What legal points apply when I use G2 data?**

The EveryInfra Terms of Service require you to make sure your use of the data follows applicable law and the terms of the relevant platform. Do not use the data for anything illegal or anything that violates privacy or intellectual property rights. Do not use bulk scraping for harassment, fraud, or other abuse. When you use personal information such as nicknames and avatars, keep only the fields your business needs.

**Which G2 data can I get?**

The EveryInfra G2 API has 7 capabilities:

- keyword search
- profile or object details
- reviews
- vendor
- alternatives
- product comparison
- category

Parameters and return fields for each capability are on the platform page: <https://everyinfra.com/en/g2-api?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=en_faq>

### Tested

Before release, we ran the 4 commands in Quick start against the live API with this repo's code.

| Command | Time (Singapore, UTC+8) | Rows | Charged |
|---|---|---|---|
| `python main.py search slack --out products.csv` | 2026-11-29 19:28 | 10 | $0.001389 |
| `python main.py product https://www.g2.com/products/slack/reviews --out product.json` | 2026-11-29 19:28 | 1 | $0.001389 |
| `python main.py reviews https://www.g2.com/products/slack/reviews --out reviews.csv` | 2026-11-29 19:29 | 21 | $0.001389 |
| `python main.py alternatives https://www.g2.com/products/slack/reviews --out alternatives.csv` | 2026-11-29 19:29 | 10 | $0.001389 |

## 中文

本仓库用 Python 或 curl 读 G2 公开数据：按关键词搜软件产品，读产品资料、用户评价和同类替代产品。只需一把 EveryInfra API Key，不用 G2 账号和 Cookie，也能作为 MCP 工具接进 Claude、Cursor。按调用次数计费，这 4 个能力每千次 $1.39（每次约 $0.0014），失败和空结果不收费。G2 共 7 个能力：<https://everyinfra.com/g2-api?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=zh_intro>

### 快速开始

```bash
git clone https://github.com/everyinfra/g2-api.git
cd g2-api
pip install -r requirements.txt
export EVERYINFRA_API_KEY=<你的 API Key>
python main.py search slack --out products.csv
python main.py product https://www.g2.com/products/slack/reviews --out product.json
python main.py reviews https://www.g2.com/products/slack/reviews --out reviews.csv
python main.py alternatives https://www.g2.com/products/slack/reviews --out alternatives.csv
```

- 不加 `--out` 时打印前 3 条 JSON；加 `--out` 存成 .csv 或 .json。CSV 带 BOM，Excel 直接打开不乱码。
- API Key 在 everyinfra.com 注册后到控制台创建，步骤见 <https://everyinfra.com/docs?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=zh_quickstart#quickstart>

### 用 curl 调

```bash
curl -X POST https://api.everyinfra.com/api/v1/social \
  -H "Authorization: Bearer $EVERYINFRA_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"platform":"g2","action":"search","params":{"keyword":"slack"}}'
```

所有能力都发到同一个地址，换 `action` 和 `params` 就行；`profile`、`reviews`、`alternatives` 的写法见 [examples/curl.sh](examples/curl.sh)。

### 接进 Claude、Cursor（MCP）

远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key；服务器由 EveryInfra 运行，不用装本地程序。

Claude Code：

```bash
claude mcp add --transport http everyinfra https://api.everyinfra.com/mcp --header "Authorization: Bearer <API Key>"
```

Cursor 等读 `mcp.json` 的客户端（[examples/mcp.json](examples/mcp.json)）：

```json
{
  "mcpServers": {
    "everyinfra": {
      "url": "https://api.everyinfra.com/mcp",
      "headers": {
        "Authorization": "Bearer <API Key>"
      }
    }
  }
}
```

Claude 网页版和桌面版的自定义连接器、ChatGPT 只能填网址：填 <https://api.everyinfra.com/mcp/all>，连接时登录 EveryInfra 并允许，不用填 Key。完整步骤见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=zh_mcp>

### 价格

| 能力 | `action` | 每千次 |
|---|---|---|
| 关键词搜索 | `search` | $1.39 |
| 主页或对象详情 | `profile` | $1.39 |
| 评价 | `reviews` | $1.39 |
| 同类替代产品 | `alternatives` | $1.39 |

- 按调用次数计费，每次约 $0.0014；失败、空结果、参数错误和鉴权失败都不收费。
- 新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=zh_pricing>
- G2 其他 3 个能力的单价见平台页 <https://everyinfra.com/g2-api?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=zh_pricing>

### 返回字段

下面是这 4 个能力实测返回的字段，含义取自接口文档每条说明的第一句，完整说明在每张表下面的链接里。

#### `search`（关键词搜索）

| 字段 | 含义 |
|---|---|
| `product_name` | 产品名称。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `reviews_url` | 评价列表页链接。 |
| `description` | 简介或描述，通常比 text 短。 |
| `vendor_name` | 厂商名称。 |
| `vendor_url` | 厂商在 G2 的主页。 |
| `rating` | 评分。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `rank` | 在所属分类里的排名。 |
| `image_url` | 图片链接。 |
| `categories` | 该产品所属的分类列表。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/g2-api/search?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=zh_fields_search>

#### `profile`（主页或对象详情）

| 字段 | 含义 |
|---|---|
| `slug` | 该条目的 URL 短名。 |
| `name` | 名称。 |
| `description` | 简介或描述，通常比 text 短。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `reviews_url` | 评价列表页链接。 |
| `alternatives_url` | 替代品对比页链接。 |
| `vendor_name` | 厂商名称。 |
| `vendor_url` | 厂商在 G2 的主页。 |
| `rating` | 评分。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `pricing_tiers` | 各套餐档位与价格。 |
| `features_text` | 功能描述。 |
| `image_urls` | 产品截图。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/g2-api/profile?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=zh_fields_profile>

#### `reviews`（评价）

| 字段 | 含义 |
|---|---|
| `record_type` | 记录类型。 |
| `product_slug` | 产品在 G2 的 URL 短名。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `aggregate_rating` | 产品的综合评分，5 分制，在汇总记录上（reviews）。 |
| `total_reviews` | 评价总数。 |
| `top_pros` | 被提及最多的优点。 |
| `top_cons` | 被提及最多的缺点。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `id` | 该记录在原平台上的唯一标识。 |
| `title` | 标题。 |
| `text` | 正文内容，已去除 HTML 标签，全文返回、不截断（个别平台的列表结果本身只有摘要，以该平台的字段说明为准）。 |
| `rating` | 评分。 |
| `author_name` | 作者昵称（显示名）。 |
| `author_job_title` | 评价人的职位。 |
| `author_business_size` | 评价人所在公司规模。 |
| `posted_at` | 发布时间，ISO 8601 格式、UTC 时区（如 2026-08-07T12:34:56+00:00）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |
| `responses` | 厂商对评价的回复。 |

完整参数和字段：<https://everyinfra.com/g2-api/reviews?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=zh_fields_reviews>

#### `alternatives`（同类替代产品）

| 字段 | 含义 |
|---|---|
| `name` | 名称。 |
| `slug` | 该条目的 URL 短名。 |
| `url` | 该记录在原平台上的可访问链接。 |
| `description` | 简介或描述，通常比 text 短。 |
| `vendor_name` | 厂商名称。 |
| `rating` | 评分。 |
| `review_count` | 评价条数，用于商品/商家类能力。 |
| `rank` | 在所属分类里的排名。 |
| `source_product_slug` | 发起对比的源产品 slug（查竞品时用）。 |
| `image_url` | 图片链接。 |
| `platform` | 数据来源平台标识，与请求里的 platform 一致（如 xiaohongshu、tiktok）。 |
| `rating_scale` | 上一列 `rating` 的满分。 |

完整参数和字段：<https://everyinfra.com/g2-api/alternatives?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=zh_fields_alternatives>

### 常见问题

**调用时要不要提供 G2 账号或 Cookie？**

不用，请求头带 `Authorization: Bearer` 和 API Key 就能调，请求体写 `platform`、`action` 和能力参数。不用扫码、维护登录状态，也不用开浏览器。

**怎么收费？失败了收不收钱？有免费额度吗？**

按调用次数计费，每千次 $1.39 起。失败、空结果、参数错误和鉴权失败都不收费。新账号有 $1 试用额度，24 小时内有效，不用信用卡，领取方式见定价页 <https://everyinfra.com/pricing?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=zh_faq>

**能把 G2 接口接进 Claude、Cursor 吗？**

能，远程 MCP 地址是 <https://api.everyinfra.com/mcp>，请求头加 `Authorization: Bearer` 和 API Key，不用装本地程序。Claude、Cursor、ChatGPT、Claude Code 配置见 <https://everyinfra.com/mcp-server?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=zh_faq>。

**用 G2 数据要注意哪些合规问题？**

EveryInfra 服务条款要求你自行确保数据用法符合适用法律和相关平台条款，禁止用于违法、侵犯隐私或知识产权，或批量抓取用于骚扰、欺诈等恶意用途。用到昵称、头像等个人信息时，只留业务用得上的字段。

**可以拿到 G2 的哪些数据？**

G2 有 7 个能力：关键词搜索、主页或对象详情、评价、厂商资料、同类替代产品、产品对比、分类列表。每个能力的参数和返回字段见平台页 <https://everyinfra.com/g2-api?utm_source=github&utm_medium=example_repo&utm_campaign=g2-api&utm_content=zh_faq>

### 实测记录

发布前用本仓的代码对线上接口跑过一遍，命令就是「快速开始」里的 4 条。

| 命令 | 时间（新加坡时间） | 返回条数 | 扣费 |
|---|---|---|---|
| `python main.py search slack --out products.csv` | 2026-11-29 19:28 | 10 | $0.001389 |
| `python main.py product https://www.g2.com/products/slack/reviews --out product.json` | 2026-11-29 19:28 | 1 | $0.001389 |
| `python main.py reviews https://www.g2.com/products/slack/reviews --out reviews.csv` | 2026-11-29 19:29 | 21 | $0.001389 |
| `python main.py alternatives https://www.g2.com/products/slack/reviews --out alternatives.csv` | 2026-11-29 19:29 | 10 | $0.001389 |

`profile` 返回的一条（正文截到 60 字，作者字段没放进来）：

```json
{
  "description": "Slack brings all your communication together in one place. I…",
  "rating": 4.5,
  "review_count": 40067,
  "rating_scale": 5
}
```

## Updates

One data API test like the ones above, every day on Telegram: [t.me/everyinfra](https://t.me/everyinfra)

每天一条数据接口实测，发在 Telegram 频道：[t.me/everyinfra](https://t.me/everyinfra)

<!-- company-info -->
## Company

EveryInfra LLC · 30 N Gould St, Ste N, Sheridan, WY 82801, USA · +1 (307) 418-3419 · [everyinfra.com](https://everyinfra.com)
<!-- /company-info -->

## License

MIT

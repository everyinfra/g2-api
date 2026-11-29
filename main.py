"""G2 API 示例（G2 API in Python）。

  python main.py search slack --out products.csv                                               # 搜产品 / search products
  python main.py product https://www.g2.com/products/slack/reviews --out product.json          # 产品资料 / product profile
  python main.py reviews https://www.g2.com/products/slack/reviews --out reviews.csv           # 用户评价 / reviews
  python main.py alternatives https://www.g2.com/products/slack/reviews --out alternatives.csv # 替代产品 / alternatives
"""
import argparse

from everyinfra import fetch, report


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("search", help="按关键词搜产品 / search products")
    s.add_argument("keyword")
    pr = sub.add_parser("product", help="产品资料 / product profile")
    pr.add_argument("url")
    r = sub.add_parser("reviews", help="用户评价 / user reviews")
    r.add_argument("url")
    al = sub.add_parser("alternatives", help="同类替代产品 / alternatives")
    al.add_argument("url")
    for x in (s, pr, r, al):
        x.add_argument("--out", help="存成 .csv 或 .json / write .csv or .json")
    a = p.parse_args()

    if a.cmd == "search":
        rows, charged = fetch("search", {"keyword": a.keyword})
    elif a.cmd == "product":
        rows, charged = fetch("profile", {"url": a.url})
    elif a.cmd == "reviews":
        rows, charged = fetch("reviews", {"url": a.url})
    else:
        rows, charged = fetch("alternatives", {"url": a.url})
    report(rows, charged, a.out)


if __name__ == "__main__":
    main()

import json
import os

from flask import Flask, make_response, request

from sbstore import (
    SIDO_CODES,
    THEME_CODES,
    fetch_all_stores,
    fetch_stores_by_sido,
)

app = Flask(__name__)


def json_response(data, status=200):
    body = json.dumps(data, ensure_ascii=False, indent=2)
    resp = make_response(body, status)
    resp.headers["Content-Type"] = "application/json; charset=utf-8"
    return resp


@app.route("/")
def hello():
    return "Hello from Railway!"


@app.route("/test")
def test():
    return "테스트 페이지입니다!"


@app.route("/api/stores")
def api_stores():
    """전국 스타벅스 매장의 grade_type, grade_detail 정보를 반환합니다.

    Query params:
      sido_cd  - 시도 코드 (예: 01=서울). 생략하면 전국 조회.
      grade    - grade_type 필터 (예: 리저브, 드라이브스루 등)
    """
    sido_cd = request.args.get("sido_cd")
    grade_filter = request.args.get("grade")

    if sido_cd:
        stores = fetch_stores_by_sido(sido_cd)
    else:
        stores = fetch_all_stores()

    if grade_filter:
        stores = [s for s in stores if grade_filter in s["grade_type"]]

    return json_response({"total": len(stores), "stores": stores})


@app.route("/api/stores/summary")
def api_stores_summary():
    """전국 매장을 grade_type 별로 집계한 요약 정보를 반환합니다."""
    sido_cd = request.args.get("sido_cd")

    if sido_cd:
        stores = fetch_stores_by_sido(sido_cd)
    else:
        stores = fetch_all_stores()

    summary: dict[str, int] = {}
    for s in stores:
        gt = s["grade_type"]
        summary[gt] = summary.get(gt, 0) + 1

    return json_response({"total": len(stores), "grade_type_summary": summary})


@app.route("/api/sido-codes")
def api_sido_codes():
    """시도 코드 목록을 반환합니다."""
    return json_response(SIDO_CODES)


@app.route("/api/theme-codes")
def api_theme_codes():
    """테마/서비스 코드 설명을 반환합니다."""
    return json_response(THEME_CODES)


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)

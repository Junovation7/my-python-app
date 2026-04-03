import requests

STARBUCKS_BASE = "https://www.starbucks.co.kr/store"

SIDO_CODES = {
    "01": "서울", "02": "광주", "03": "대구", "04": "대전",
    "05": "부산", "06": "울산", "07": "인천", "08": "경기",
    "09": "강원", "10": "경남", "11": "경북", "12": "전남",
    "13": "전북", "14": "충남", "15": "충북", "16": "제주",
    "17": "세종",
}

THEME_CODES = {
    "T01": "드라이브 스루",
    "T03": "스타벅스 리저브™",
    "T05": "피지오",
    "T09": "주차",
    "T10": "외화 결제",
    "T12": "커뮤니티 스토어",
    "T20": "무선인터넷",
    "T21": "현금없는 매장",
    "T22": "나이트로 콜드 브루 커피",
    "T27": "워크스루",
    "T30": "블론드",
    "T36": "식약처 위생등급제 인증",
    "T43": "딜리버스",
    "T48": "에코 매장",
    "T64": "나우 브루잉 매장",
    "T66": "패스트 서브 매장",
    "P01": "전기차충전소",
    "P02": "펫 존 매장",
    "P10": "공항내",
    "P20": "대학가",
    "P30": "리조트",
    "P40": "입점",
    "P50": "해안가",
    "P60": "터미널/기차역",
    "P70": "병원",
    "P80": "지하철 인접",
    "P90": "공기청정기",
}


def _classify_grade(theme_state: str) -> tuple[str, list[str]]:
    """Derive grade_type and grade_detail from theme_state string.

    grade_type: 매장의 대표 등급/유형
    grade_detail: 해당 매장의 모든 테마·서비스 태그 목록
    """
    codes = [c for c in theme_state.split("@") if c] if theme_state else []

    has_reserve = "T03" in codes
    has_dt = "T01" in codes
    has_community = "T12" in codes
    has_eco = "T48" in codes
    has_walktru = "T27" in codes
    has_now_brewing = "T64" in codes
    has_fast_serve = "T66" in codes

    if has_reserve and has_dt:
        grade_type = "리저브 드라이브스루"
    elif has_reserve:
        grade_type = "리저브"
    elif has_dt and has_walktru:
        grade_type = "드라이브스루 & 워크스루"
    elif has_dt:
        grade_type = "드라이브스루"
    elif has_community:
        grade_type = "커뮤니티 스토어"
    elif has_eco:
        grade_type = "에코 매장"
    elif has_now_brewing:
        grade_type = "나우 브루잉"
    elif has_fast_serve:
        grade_type = "패스트 서브"
    else:
        grade_type = "일반"

    grade_detail = [THEME_CODES[c] for c in codes if c in THEME_CODES]

    return grade_type, grade_detail


def fetch_all_stores() -> list[dict]:
    """Fetch every Starbucks store in Korea and attach grade info."""
    all_stores = []

    for sido_cd, sido_nm in SIDO_CODES.items():
        resp = requests.post(
            f"{STARBUCKS_BASE}/getStore.do",
            data={
                "ins_lat": "37.5108295",
                "ins_lng": "127.02928809999999",
                "p_sido_cd": sido_cd,
                "p_gugun_cd": "",
                "in_biz_cd": "",
                "iend": 3000,
                "set_date": "",
            },
            timeout=30,
        )
        resp.raise_for_status()
        stores = resp.json().get("list", [])

        for s in stores:
            grade_type, grade_detail = _classify_grade(s.get("theme_state", ""))
            all_stores.append(
                {
                    "s_name": s.get("s_name", ""),
                    "s_code": s.get("s_code", ""),
                    "sido_name": s.get("sido_name", ""),
                    "gugun_name": s.get("gugun_name", ""),
                    "doro_address": s.get("doro_address", ""),
                    "tel": s.get("tel", ""),
                    "lat": s.get("lat", ""),
                    "lot": s.get("lot", ""),
                    "open_dt": s.get("open_dt", ""),
                    "grade_type": grade_type,
                    "grade_detail": grade_detail,
                }
            )

    return all_stores


def fetch_stores_by_sido(sido_cd: str) -> list[dict]:
    """Fetch stores for a single sido and attach grade info."""
    if sido_cd not in SIDO_CODES:
        return []

    resp = requests.post(
        f"{STARBUCKS_BASE}/getStore.do",
        data={
            "ins_lat": "37.5108295",
            "ins_lng": "127.02928809999999",
            "p_sido_cd": sido_cd,
            "p_gugun_cd": "",
            "in_biz_cd": "",
            "iend": 3000,
            "set_date": "",
        },
        timeout=30,
    )
    resp.raise_for_status()
    stores = resp.json().get("list", [])

    results = []
    for s in stores:
        grade_type, grade_detail = _classify_grade(s.get("theme_state", ""))
        results.append(
            {
                "s_name": s.get("s_name", ""),
                "s_code": s.get("s_code", ""),
                "sido_name": s.get("sido_name", ""),
                "gugun_name": s.get("gugun_name", ""),
                "doro_address": s.get("doro_address", ""),
                "tel": s.get("tel", ""),
                "lat": s.get("lat", ""),
                "lot": s.get("lot", ""),
                "open_dt": s.get("open_dt", ""),
                "grade_type": grade_type,
                "grade_detail": grade_detail,
            }
        )

    return results

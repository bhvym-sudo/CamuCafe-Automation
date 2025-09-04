import asyncio
import httpx
import requests
import json


menu_url = "https://student.bennetterp.camu.in/api/mess-management/get-student-menu-list"

async def get_sid(email, password):
    login_url = "https://student.bennetterp.camu.in/login/validate"
    payload = {
        "dtype": "M",
        "Email": email,
        "pwd": password
    }
    try:
        async with httpx.AsyncClient(follow_redirects=True) as client:
            response = await client.post(login_url, json=payload)
            if response.status_code != 200:
                return None
            session_id = response.cookies.get("connect.sid")
            if not session_id:
                return None
            # print("found session id: "+ session_id)
            return {
                'session_id': session_id,
            }
    except Exception:
        print("cant login")

def get_menu(email, password, stu_id, in_id, day):
    sid_info = asyncio.run(get_sid(email, password))
    if not sid_info or not sid_info.get('session_id'):
        print("sid not there")
    session_id = sid_info['session_id']

    headers = {
        "accept": "application/json, text/plain, */*",
        "accept-encoding": "gzip, deflate, br, zstd",
        "accept-language": "en-US,en;q=0.5",
        "appversion": "v2",
        "cache-control": "no-cache",
        "clienttzofst": "330",
        "content-type": "application/json",
        "origin": "https://student.bennetterp.camu.in",
        "pragma": "no-cache",
        "priority": "u=1, i",
        "referer": "https://student.bennetterp.camu.in/v2/cafeteria",
        "sec-ch-ua": "\"Not;A=Brand\";v=\"99\", \"Brave\";v=\"139\", \"Chromium\";v=\"139\"",
        "sec-ch-ua-mobile": "?0",
        "sec-ch-ua-platform": "\"Windows\"",
        "sec-fetch-dest": "empty",
        "sec-fetch-mode": "cors",
        "sec-fetch-site": "same-origin",
        "sec-gpc": "1",
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/139.0.0.0 Safari/537.36",
        "cookie": f"connect.sid={session_id}"
    }

    payload = {"stuId": stu_id, "InId": in_id, "day": day}

    r = requests.post(url=menu_url, headers=headers, json=payload)
    obj = r.json()

    meals = (((obj or {}).get("output") or {}).get("data") or {}).get("oMealList") or []

    if meals:
        breakfast = meals[0]
        menu_res = json.dumps(breakfast, indent=2)
    else:
        menu_res = json.dumps({}, indent=2) 

    try:
        return menu_res
    except Exception:
        return {"status_code": r.status_code, "text": r.text}


result = get_menu("S24CSEU1157@bennett.edu.in", "Bhvym@2006", "66b1e80c18c0d2eb51071338", "663474b11dd0e9412a1f793f", "THU")
print(result)

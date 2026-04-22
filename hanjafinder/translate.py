import requests

def google_translate(text, source_lang="ja", target_lang="ko"):
    url = f"https://translate.googleapis.com/translate_a/single"
    params = {
        "client": "gtx",
        "sl": source_lang,
        "tl": target_lang,
        "dt": "t",
        "q": text
    }
    response = requests.get(url, params=params)
    translated = response.json()[0][0][0]
    return translated
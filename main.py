# %%
import requests
import urllib
import os
from dotenv import load_dotenv
import datetime

# %%
# .envよりアクセス情報の読み込み
load_dotenv()

accessToken = os.getenv('accessToken')

# HTTPヘッダーの設定
headers = {
    'Accept': 'application/json',
    'Accept-Charset': 'utf-8',
    'Accept-Encoding': 'gzip',
    'Accept-Language': 'en-US',
    'Authorization': f'Bearer {accessToken}',
    'Content-Type': 'application/json',
    'Content-Language': 'en-US',
}

import gspread
from oauth2client.service_account import ServiceAccountCredentials

service_json = os.getenv('service_json')

# 認証情報の設定
scope = ["https://spreadsheets.google.com/feeds", "https://www.googleapis.com/auth/drive"]
creds = ServiceAccountCredentials.from_json_keyfile_name(service_json+'.json', scope)

# クライアントの作成
client = gspread.authorize(creds)

# スプレッドシートの取得
spreadsheet = client.open('ebay_research') # スプレッドシート名を入力

# ワークシートの取得
worksheet = spreadsheet.sheet1



# %%
keyword = 'Air Jordan 1' # 検索キーワードを指定

# %%
resource_uri = R'https://api.ebay.com/buy/browse/v1/item_summary/search?'
uri_para = {
    'q': keyword,
    # 'gtin': <string>,
    # 'charity_ids': <string>,
    # 'fieldgroups': <string>,
    # 'compatibility_filter': <CompatibilityFilter>,
    # 'auto_correct': <string>,
    # 'category_ids': <string>,
    # 'filter': <FilterField>,
    # 'sort': <SortField>,
    'limit': 10,
    # 'offset': <string>,
    # 'aspect_filter': <AspectFilter>,
    # 'epid': <string>,
}
# 設定したクエリパラメータを追加する
resource_uri += urllib.parse.urlencode(uri_para)

# %%
response = requests.get(resource_uri, headers=headers)

# %%
dt_now = datetime.datetime.now() # 現在時刻を取得

# %%
print(dt_now.strftime('%Y年%m月%d日 %H:%M 更新'))

# %%
data = response.json()
for i, itemSummary in enumerate(data['itemSummaries']):
    print(i+1, ':', itemSummary['title'])

# %%
item_lists = []
for i, itemSummary in enumerate(data['itemSummaries']):
    L = [i+1, '=image(\"'+itemSummary['image']['imageUrl']+'\")', itemSummary['title'], itemSummary['price']['currency']+':'+itemSummary['price']['value'], itemSummary['seller']['username'], itemSummary['itemWebUrl']]
    item_lists.append(L)

# %%
column_alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ' # 列のアルファベット指定用の文字列
column = column_alphabet[len(item_lists[0])]
row = len(data['itemSummaries'])+2
worksheet.update(f'A3:{column}{row}', item_lists, value_input_option='USER_ENTERED')

worksheet.update_acell('C1', dt_now.strftime('%Y年%m月%d日 %H:%M 更新'))



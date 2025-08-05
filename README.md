ebayAPIを利用してkeyword(例:Air Jordan 1)の商品情報を取得するスクリプトです。
出力結果はgoogleスプレッドシートに保存されます。
例として、keywordでの検索結果上位10個の商品について、画像、商品名　価格、販売者、サイトurlを取得していますが、APIで取得できる項目について適宜変更可能です。
.env_sampleにaccessToken, gcpのkeyが入ったjsonファイル名を指定して.envで保存して使用します。

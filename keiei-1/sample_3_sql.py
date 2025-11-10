#sample_3.csvの数値のカンマを除去、sample_4.csvに保存
import sqlite3
import csv
import pandas as pd

#元のcsvファイル
input_file = "sample_3.csv"
#カンマを除去した後の保存先
output_file = "sample_4.csv"

#csv読み込み
df = pd.read_csv(input_file)
#全てのセル内のカンマを削除
df = df.replace({',':''}, regex = True)
#クリーンなcsvを保存
df.to_csv(output_file, index = False)

#データベースに接続
conn = sqlite3.connect('sample_4.db')
cursor = conn.cursor()
#テーブルを作成
cursor.execute('''
    CREATE TABLE IF NOT EXISTS my_table(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        company TEXT,
        year INTEGER,
        operating_profit INTEGER,
        sales INTEGER,
        ordinary_income INTEGER,
        net_income INTEGER,
        total_assets INTEGER,
        equity INTEGER,
        liabilities INTEGER

        )
    ''')
#csvファイルを開く
with open('sample_4.csv','r',encoding = 'utf-8')as csvfile:
    reader = csv.reader(csvfile)
    #ヘッダー行をスキップ
    next(reader,None) 
    #csvファイルのデータをテーブルに挿入
    for row in reader:
        cursor.execute('''
            INSERT INTO my_table(company,year,operating_profit,sales,ordinary_income,net_income,total_assets,equity,liabilities)
            VALUES(?,?,?,?,?,?,?,?,?)
        ''',(row[0],int(row[1]),int(row[2]),int(row[3]),int(row[4]),int(row[5]),int(row[6]),int(row[7]),int(row[8])))
    conn.commit()
#データベース接続を閉じる
conn.close()
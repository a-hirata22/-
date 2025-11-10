#練習
import sqlite3
import csv
#データベースに接続
conn = sqlite3.connect('sample_1.db')
cursor = conn.cursor()
#テーブルを作成
cursor.execute('''
    CREATE TABLE IF NOT EXISTS my_table(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        a INTEGER,
        b INTEGER,
        c INTEGER,
        d INTEGER,
        e INTEGER
        )
    ''')
#csvファイルを開く
with open('sample_1.csv','r',encoding = 'utf-8')as csvfile:
    reader = csv.reader(csvfile)
    #ヘッダー行をスキップ
    next(reader,None) 
    #csvファイルのデータをテーブルに挿入
    for row in reader:
        cursor.execute('''
            INSERT INTO my_table(a,b,c,d,e)
            VALUES(?,?,?,?,?)
        ''',(int(row[0]),int(row[1]),int(row[2]),int(row[3]),int(row[4])))
    conn.commit()
#データベース接続を閉じる
conn.close()



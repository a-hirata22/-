#使いません(練習)
import sqlite3
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import pandas as pd

#JSONでもらう
class Item(BaseModel): 
    #会社の名前を入力する
    query_company : str
    
app = FastAPI()
origins = [
    "http://localhost:3000"
] #同じIPアドレスを使ってポート番号で分けてバック・フロントを立ち上げる↓

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,  
    allow_credentials=True,
    allow_methods=["*"],#*は全部許す
    allow_headers=["*"],
)


@app.post("/keisan")
def select(item : Item):
    #データベースに接続
    with sqlite3.connect("sample_3.db") as conn:
        cur = conn.cursor()
        cur.execute("SELECT * FROM my_table")
        rows = cur.fetchall()
        #データベースに検索結果を取得する
        data = ("%" + item.query_company + "%",)
        #テーブルmy_tableの中からitem_company.queryが含まれる項目を抽出
        #?にitem.queryを入れる
        sql = "SELECT * FROM my_table WHERE company LIKE (?)"
        #fetchall()するとタプル(配列)で返る
        tables_list = conn.execute(sql,data).fetchall()
        #辞書リストに変換
        dic_list = []
        for row in tables_list:
            id = row[0],
            company = row[1],
            year = row[2],
            operating_profit = row[3],
            sales = row[4]
            ordinary_income = row[5],
            net_income = row[6],
            total_assets = row[7],
            equity = row[8],
            liabilities = row[9]

            #売上高営業利益率の計算
            #売上高営業利益率(operating_profit_margin)=営業利益(operating_profit)÷売上高(sales)×100
            operating_profit_margin = operating_profit / sales * 100 

            dic={
                "id":id,
                "company" : company,
                "year" : year,
                "operating_profit" : operating_profit,
                "sales" : sales,
                "ordinary_income" : ordinary_income,
                "net_income" : net_income,
                "total_assets" : total_assets,
                "equity" : equity,
                "liabilities" : liabilities,

                "operating_profit_margin":operating_profit_margin
            }


            dic_list.append(dic)

        return JSONResponse(content=dic_list)

#1,nodeでnpm install axios
#2,実行でSQLを作成   
#3,appを実行する→コマンドプロンプトでC:\Users\t23067\jinnjya-next-app\app\kensaku2>uvicorn app:app --reload　　位置注意
#4,nodeでnpm run dev


    
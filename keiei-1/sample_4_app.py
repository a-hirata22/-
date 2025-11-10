#sample_4.dbから値を取り出し、計算・API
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
    allow_origins = origins,  
    allow_credentials = True,
    allow_methods = ["*"],#*は全部許す
    allow_headers = ["*"],
)


@app.post("/keisan")
def select(item : Item):
    #データベースに接続
    with sqlite3.connect("sample_4.db") as conn:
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
            sales = row[4],
            ordinary_income = row[5],
            net_income = row[6],
            total_assets = row[7],
            equity = row[8],
            liabilities = row[9]

            #売上高営業利益率(operating_profit_margin)=営業利益(operating_profit)÷売上高(sales)×100
            #print(operating_profit[0],sales[0])
            operating_profit_margin = int(operating_profit[0]) / int(sales[0]) * 100 

            #売上高純利益率net_profit_margin=net_income / sales
            net_profit_margin = int(net_income[0]) / int(sales[0]) * 100

            #ROA（純資産利益率）roa=ordinary_income / total_assets
            roa = int(ordinary_income[0]) / int(total_assets[0]) * 100

            #ROE（自己資本利益率）roe=net_income / equity
            roe = int(net_income[0]) / int(equity[0]) * 100

            #自己資本比率equity_ratio=equity / total_assets
            equity_ratio = int(equity[0]) / int(total_assets[0]) * 100

            #負債比率debt_to_equity=liabilities / equity
            print(liabilities,equity)
            debt_to_equity = int(liabilities) / int(equity[0]) * 100

            #総資産回転率asset_turnover=sales / total_assets 単位：回
            asset_turnover = int(sales[0]) / int(total_assets[0])  
            

            dic={
                "id":id[0],
                "company" : company[0],
                "year" : year[0],
                "operating_profit" : operating_profit[0],
                "sales" : sales[0],
                "ordinary_income" : ordinary_income[0],
                "net_income" : net_income[0],
                "total_assets" : total_assets[0],
                "equity" : equity[0],
                "liabilities" : liabilities,

                "operating_profit_margin" : operating_profit_margin,
                "net_profit_margin" : net_profit_margin,
                "roa" : roa,
                "roe" : roe,
                "equity_ratio" : equity_ratio,
                "debt_to_equity" : debt_to_equity,
                "asset_turnover" : asset_turnover


            }


            dic_list.append(dic)

        return JSONResponse(content=dic_list)

#1,nodeでnpm install axios
#2,実行でSQLを作成   
#3,appを実行する→コマンドプロンプトでC:\Users\t23067\jinnjya-next-app\app\kensaku2>uvicorn app:app --reload　　位置注意
#4,nodeでnpm run dev


    
#夜間光、窒素酸化物、駐車場密度、売上高　のダミーデータの作成
import pandas as pd
import numpy as np#数値計算を拘束で行うためのライブラリ

n = 20 #データ件数

np.random.seed(42)#毎回同じデータを生成する、毎回同じ乱数を再現する
data = {
    "night_light": np.random.uniform(10, 100, n).round(2),       
    "NOx": np.random.uniform(0.01, 0.2, n).round(3),     
    "parking_density": np.random.uniform(50, 300, n).round(1),      
    "sales": np.random.uniform(1000000, 10000000, n).round(0)  
}

df = pd.DataFrame(data)#表形式（DataFrame）に変換する

print(df)
df.to_csv("sample_5.csv", index=False, encoding="utf-8")
print("ダミーデータをに保存しました。")
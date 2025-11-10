#sample_6.csvから１年後の利益profit(+1)の列を追加
import pandas as pd

# CSVファイルを読み込み
filename = "C:/Users/t23067/keiei-1/sample_6.csv" 
df = pd.read_csv(filename)

# profit列を1行上にずらす
df["profit(+1)"] = df["profit"].shift(-1)

# 最終行（profitが欠損になった行）を削除
#df = df.dropna(subset=["profit(+1)"])

# 列名を変更
#df = df.rename(columns={"profit": "profit(+1)"})

# 結果を確認
print(df)

# 必要なら新しいCSVに保存
df.to_csv("C:/Users/t23067/keiei-1/sample_7.csv", index=False)
#sample_8.csvからモデルの学習・性能を確認
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score#決定係数R^2を計算
from sklearn.metrics import mean_absolute_error, root_mean_squared_error#平均絶対誤差(MAE)を計算,RMSEを計算
from sklearn import datasets,model_selection,metrics
import pandas as pd
import pickle

filename = "C:/Users/t23067/keiei-1/sample_8.csv"
df = pd.read_csv(filename)

#最終行（profit(+1)が欠損になった行）を削除
df_alt = df.dropna(subset=["profit(+1)"])

df_input = df_alt.iloc[:,0:3]#:行は全て、列は3列目を含めない
df_label = pd.Series(data = df_alt["profit(+1)"])#リストにする

input_train, input_test, output_train, output_test = model_selection.train_test_split(df_input, df_label, test_size=0.2, random_state=42)
#再現性のある実験を行うとき→ test_size=0.2, random_state=42
#モデルの学習
lr = LinearRegression()
lr.fit(df_input,df_label)

# 回帰　
pred_lr = lr.predict(input_test)
print(output_test,pred_lr)
# 評価
# 決定係数(R2),1に近いと性能が良い
r2_lr = r2_score(output_test, pred_lr)
# 平均絶対誤差(MAE),0に近いと誤差が少ない
mae_lr = mean_absolute_error(output_test, pred_lr)
rmse_lr=root_mean_squared_error(output_test, pred_lr)

print("\n【 評価結果 】")
print(f"R2（決定係数）：{r2_lr:.3f}")
print(f"MAE（平均絶対二乗誤差）：{mae_lr:.3f}")
print(f"RMSE（平方平均二乗誤差）：{rmse_lr:.3f}")

# 回帰係数（係数）0.25*sales+0.25*stocks+intercept=predict
print("\n【 回帰式 】")
print("Coef（回帰係数）：",lr.coef_)
# 切片
print("Intercept（切片）：", lr.intercept_)

test = 4.0000000e-01*100 + -3.1918912e-16*150 + 2.0000000e-01*50 + 50.0
print(f"\n{test}")
print(f"{test:.2f}")
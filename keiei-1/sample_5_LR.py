#sample_5.csvのモデルの学習・性能の確認
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score#決定係数R^2を計算
from sklearn.metrics import mean_absolute_error, root_mean_squared_error#平均絶対誤差(MAE)を計算,RMSEを計算
from sklearn import datasets,model_selection,metrics
import pandas as pd
import pickle

filename = "C:/Users/t23067/keiei-1/sample_5.csv"
sales = pd.read_csv(filename)

sales_input = sales.iloc[:,0:2]#:行は全て、列は2列目まで
sales_label = pd.Series(data = sales["sales"])
input_train, input_test, output_train, output_test = model_selection.train_test_split(sales_input, sales_label)

#モデルの学習
lr = LinearRegression()
lr.fit(input_train,output_train)

# 回帰　
pred_lr = lr.predict(input_test)
print(output_test,pred_lr)
# 評価
# 決定係数(R2),1に近いと性能が良い
r2_lr = r2_score(output_test, pred_lr)
# 平均絶対誤差(MAE),0に近いと誤差が少ない
mae_lr = mean_absolute_error(output_test, pred_lr)
rmse_lr=root_mean_squared_error(output_test, pred_lr)

print("R2 : %.3f" % r2_lr)
print("MAE : %.3f" % mae_lr)
print("RMSE : %.3f" % rmse_lr)

# 回帰係数
print("Coef = ", lr.coef_)
# 切片
print("Intercept =", lr.intercept_)
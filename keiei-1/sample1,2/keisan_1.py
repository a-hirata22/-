#練習
import sqlite3

#データベースをリストとして取り出す
con = sqlite3.connect('./sample_1.db')
cur = con.cursor()
cur.execute("SELECT * FROM my_table")
rows = cur.fetchall()
#print("ROWS",rows)

# a列の値だけ取り出してリストにする
a_values = [row[0] for row in rows]
b_values = [row[1] for row in rows]
# 合計
total_a = sum(a_values)
print("a列の合計:", total_a)

# 平均
avg_a = total_a / len(a_values)
print("a列の平均:", avg_a)

print("b列の最大:", max(b_values))

for row in rows:
    values = row[1:]  # 先頭(id)をスキップ
    total = sum(values)
    if total > 0:  # 0除算防止
        percentages = [f"{v/total*100:.0f}%" for v in values]
    else:
        percentages = ["0%" for _ in values]
    print(f"ID {row[0]} -> {percentages}")

for row in rows:
    values = row[1:]  # 先頭(id)をスキップ
    new_values = [v + 5 for v in values]
    print(f"ID {row[0]} -> {new_values}")

#関数化
#def add_to_values(row, add_num=5):
    #return [v + add_num for v in row[1:]]
#print(add_to_values((1, 20, 30, 40)))
# 出力: [25, 35, 45]
#print(add_to_values((2, 5, 10, 15), add_num=10))
# 出力: [15, 20, 25]
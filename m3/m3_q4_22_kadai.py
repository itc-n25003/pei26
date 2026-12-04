'''
is演算子について確認するための課題です。
m3_q4_22.pyを参考に、is と == の違いを確認するコードを完成させてください。

① list_a と list_b に、同じ内容のリストを作成します。
② list_a と list_b について、次の2つの結果を出力してください。
   ・list_a is list_b の結果
   ・list_a == list_b の結果
③ list_c に list_a を代入します。
④ list_a と list_c について、次の2つの結果を出力してください。
   ・list_a is list_c の結果
   ・list_a == list_c の結果

【確認ポイント】
・is は、2つの変数が同じオブジェクトを参照しているかを調べます。
・== は、2つの値の内容が等しいかを調べます。
・list_c = list_a は新しいリストを作らず、list_a と同じオブジェクトを参照します。
'''
list_a = [1,2,3]
list_b = [1,2,3]

result_is_ab = list_a is list_b
result_eq_ab = list_a == list_b

print(result_is_ab)
print(result_eq_ab)

list_c = list_a

result_is_ac = list_a is list_c
result_eq_ac = list_a == list_b

print(result_is_ac)
print(result_eq_ac)

'''
==演算子とis演算子の違い、およびNoneとの比較方法について調べてください。
調べた内容をもとに、これらを使ったコード例を作成し、実行結果を確認してください。
実行確認ができたら、プッシュしたコードのURLを提出してください。
'''

a =['a','b','c']
b = a
c =['a','b','c']
d = ''
e = None
result_eq_ab = a == b
result_eq_ac = a == c
result_is_ac = a is c
result_d = d is None
result_e = e is  None

print(result_eq_ab)
print(result_eq_ac)
print(result_is_ac)
print(result_d)
print(result_e)

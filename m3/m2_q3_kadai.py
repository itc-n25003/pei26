'''
①list_a に [-4, 5, 6, 'Hello', 'World', 7, -8, 9] を格納してください
②list_a[6]の絶対値を出力してください
③list_a[0] + list_a[1]のbool値を出力してください
④list_a[2]の2進数表示をしてください。ただし0bは外して表示してください
⑤list_a[3]とlist_a[4]の文字列を連結して表示してください

実行が確認できたらPUSHしたコードのURLを提出してください。
'''

list_a = [-4, 5, 6, 'Hello', 'World', 7, -8, 9]

result1 = abs(list_a[6])
print(result1)

result2 = bool(list_a[0] + list_a[1])
print(result2)

result3 = bin(list_a[2])
print(result3[2:])

result4 = list_a[3] +list_a[4]
print(result4)

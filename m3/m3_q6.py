# 次のプログラムの説明およびプログラムを読んで、プログラム中の[]に入れる適切な語句を、解答群の中から選べ

def adjust_recipe(recipe_kosaji, recipe_servs, cook_servs):
	adjust_kosaji = []	# ...(30)ア:recipe_kosaji * (cook_servs / recipe_sarvs)
	return adjust_kosaji

def round_kosaji(adjust_kosaji):
	int_part = int(adjust_kosaji)
	[]	# ...(31)イ:adjust_kosaji - int_part
	if frac_part >= 0.5:
		return str(int_part) + '.5'
	else:
		retunr str(int_part)

recipe_servs = int(input('レシピは何人前？:'))

saji_type = ''
while saji_type [] ['L', 'S']:	# ...(32)エ: not in
	saji_type = input('レシピのさじの種類は？ (大さじはL、小さじはS):')

saji_name = '大さじ' if saji_type =='L' else '小さじ'
recipe_saji = float(input(f'レシピは{saji_name}何杯？:'))

cook_servs = int(input('作る料理は何人前?:'))

recipe_kosaji = [] if saji_type == 'L' else recipe_saji	# ...(33)ア:recipe_saji * 3
adjust_kosaji = adjust_recipe(recipe_kosaji, recipe_servs, cook_servs)

[] #...(34) イ:cook_oosaji,cok=ok_kosaji = divmod(adjust_kosaji,3)

print(f'{cook_servs}人前では、大さじが{cook_oosaji:.0f}杯と小さじが{round_kosaji(adjust_kosaji)}杯です。')

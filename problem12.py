# program to fill in a letter template given below with name and date

letter ='''Dear <|Name|>,
you are selected!
<|Date|>'''

print(letter.replace("<|Name|>","Bhaskar").replace("<|Date|>","08 0ctober 2026"))
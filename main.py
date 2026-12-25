entry = 'Whisk 200g Greek yogurt with 1 scoop vanilla whey, fold in frozen berries and 1 tbsp chia, top with granola and honey: creamy, crunchy, ~35g protein in 5 minutes.'
with open("entry.txt","w",encoding="utf-8") as f:
    f.write(entry)
print(entry)

cities = ["rome", "london", "haifa", "lod", "jerusalem"]

longest = ""
for city in cities:
    if len (longest) < len(city):
        longest = city
print(longest)

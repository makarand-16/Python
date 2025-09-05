
#shallow copy and deep copy

lang = ["CPP","Java","Python",["Go","Rust","Dart"]]

newList = lang.copy()

print(lang)
print(newList)


lang[3][1] = "JavaScript"
print(lang)
print(newList)

lang[1] = "HTML"
print(lang)
print(newList)



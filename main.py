file_read = open("demo.html", "r")
print("Opening file in reading mode ----->")
print(file_read.read())
file_read.close()











file_write = open("demo.html","w")
print("opening file in writing mode ---->")
file_write.write("Everything is deleted, (Except me)")
file_write.close()



file_append = open('demo.html', 'a')
print("Opening file in append mode ----->")
file_append.write("""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Demo(backup)</title>
</head>
<body>
    <h1>Myself</h1>
    <p>My name is Ahmed Yafee. I am a student. I am in class six.</p>
</body>
</html>""")
file_append.close()

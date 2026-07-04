data = True
count = 1
word = "python"
with open(r"File Operations\sample.txt",'r') as f:
    while data:
        data = f.readline()
        
        if(word in data):
            print(f"{word} found at line number {count}")
            break

        count += 1
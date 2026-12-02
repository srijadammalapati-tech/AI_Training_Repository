# Print function parameteres and variations
print("Apple","Banana","yolo",sep="|",end=",,,")
print(1,2,3,4,5,sep = "**")
print("hello\n"*6)
print("you are wonderful\n and you are doing a fantastic job\n \"Srija\"")
with open("testfile.txt","a") as x:
    print("this is the append test i am doing here", file=x)

print("hello world", file = open("testfile.txt","a"))
print("this is a demo of flush parameter",flush=True)
import time

# 1. WITHOUT flush (Default: flush=False)
# Waits 3 seconds with a blank line, then prints "Loading..." all at once
print("Without flush: ", end="")
for _ in range(3):
    print(".", end="")
    time.sleep(1)
print(" Done!")

# 2. WITH flush=True
# Prints each dot immediately every 1 second like a real loading bar
print("With flush:    ", end="", flush=True)
for _ in range(3):
    print(".", end="", flush=True)
    time.sleep(1)
print(" Done!")

print("1"*3)
print("1"+"gentleman")
a=[1,2,3,4,5]
print(*a,sep="}")

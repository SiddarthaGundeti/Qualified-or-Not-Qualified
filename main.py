m=int(input())
p=int(input())
marks=(m>35) and (p>35)
sum=(m+p)>=100
if (marks or sum):
    print("Qualified")
else:
    print("Not Qualified")

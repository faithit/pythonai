#open(filename,mode)
#modes-read(r),write(w),append(a),create(x)
#write(w)
file=open('demo.txt','w')
file.write("This is python ")
file.close()
#read-r
#read().to read the contents
x=open('demo.txt','r')
print(x.read())
x.close()
#append-a
z=open('demo.txt','a')
z.write("\n hello good morning!!")
z.close()
#read,readlines(),readline()
y=open('demo.txt','r')
print(y.read())
y.close()

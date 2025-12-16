from tkinter import *
from tkinter.ttk import *
root=Tk()
root.title("Mathematical  table generator")


def GenerateTable():
    tables=""
    value=endal.get()
    num=theNum.get()

    for i in range(value+1):
        tables += str(num)+" X "+str(i)+" = "+str(num*i)+"\n"
    table.configure(text=tables)


titlelabel=Label(root,text="Mathematical Table")
titlelabel.grid(row=0, column=0, columnspan=3,pady=25)

captionlabel=Label(root,text="Number and Range")
captionlabel.grid(row=1,column=0,pady=10)

theNum = IntVar()
numbers=Combobox(root,textvariable=theNum,width=4)
numbers['values'] = tuple(range(101))
numbers.grid(column=1,row=1)

endal =IntVar()
r10=Radiobutton(root,text="10",variable=endal,value=10)
r10.grid(row=1,column=2,padx=30)

r20=Radiobutton(root,text="20",variable=endal,value=20)
r20.grid(row=2,column=2,padx=30)

r30=Radiobutton(root,text="30",variable=endal,value=30)
r30.grid(row=3,column=2,padx=30)

generatebutton=Button(root,text="Generate",command=GenerateTable)
generatebutton.grid(row=4,column=1)

table=Label(root,anchor="center")
table.grid(row=5,column=1,pady=20)



root.mainloop()
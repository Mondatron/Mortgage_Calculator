# mortgage calculator version 22.01

import tkinter as tk
from PIL import ImageTk,Image
from tkinter import messagebox

# formating control
h=480
w=450
padding = 3 
txtsize=10 # all text sizes
fpadding=30 # frame padding internal
fpadext=4 # frame padding exteranl
fsizeH = 2 # frame height
fsizeW = 20 # frame width


# set up window
main = tk.Tk()
main.title("MORTGAGE CALCULATOR V22.01")
main.iconbitmap("house_red.ico")
main.geometry(str(w) + "x" + str(h))
main.resizable(0,0)


# back ground image
bg = tk.PhotoImage(file="bg_house.png")
label_bg = tk.Label(main, image=bg)
label_bg.place(x=0,y=0,relwidth=1,relheight=1)

#my_imag1 = ImageTk.PhotoImage(Image.open("images/banner1.png"))

# set tkinker variables
house = tk.StringVar()
deposit = tk.StringVar()
mort = tk.StringVar()
house.set("Enter A Value")
deposit.set("Enter A Value")
mort.set("To Be Calculated")


	
# mortgage calculation function

def mortgage():
	global mutuo
	global monthly
	global mylabel05b
	global mylabel06b

	mutuo = "Not defined"
	monthly = "Not defined"

	try:
		dep=float(entry02.get())
		hos=float(entry01.get())
		rate=(float(entry03.get()))/1200 # change to percentage
		dura=(float(entry04.get()))*12
		mutuo = hos - dep #mortgage amount
		monthly = (mutuo*(rate*(1+rate)**(dura)))/(((1+rate)**dura)-1) # monthly payment
		entry05.delete(0, "end")	
		entry05.insert(0, round(mutuo,2))
		entry06.delete(0, "end")	
		entry06.insert(0, round(monthly,2))
	except:
		messagebox.showwarning("Error! Please Enter Data","Warning")
		entry05.delete(0, "end")	
		entry05.insert(0, "Calculation Not Possible")
		entry06.delete(0, "end")	
		entry06.insert(0, "Calculation Not Possible")
	


# data calculated mortgage data
def datasave():

	try:
		dep=float(entry02.get())

		deps = "Deposit: "+ str(dep) # deposit string
		hos=float(entry01.get())
		rate=(float(entry03.get()))/1200 # change to percentage
		dura=(float(entry04.get()))*12
		mutuo = hos - dep #mortgage amount
		monthly = (mutuo*(rate*(1+rate)**(dura)))/(((1+rate)**dura)-1) # monthly payment
	
		file1 = open("Mortgage.txt"+str(hos),"w")
		file1.write(deps + "\n")
		file1.close

	except:
		messagebox.showwarning("Error! No DATA!")
			

##### frame01 for the inputs #####
frame01 = tk.LabelFrame(main, padx=fpadding, pady=fpadding, text="MORTGAGE DETAILS")
frame01.pack(padx=fpadext, pady=fpadext)


# house value
mylabel01 = tk.Label(frame01, text="          HOUSE VALUE(£/$/€):  ", font=("TkDefaultFont", txtsize), padx=padding, pady=padding)
mylabel01.grid(row=0, column=0)
entry01 = tk.Entry(frame01, font=("Arial", txtsize), bd=padding) #entry01 = tk.Entry(frame01, textvariable=house)
entry01.grid(row=0, column=1)
entry01.insert(0, house.get())


# house deposit
mylabel02 = tk.Label(frame01, text="       DEPOSIT VALUE(£/$/€):  ", font=("Arial", txtsize), padx=padding, pady=padding)
mylabel02.grid(row=1, column=0)
entry02 = tk.Entry(frame01, font=("Arial", txtsize), bd=padding)
entry02.grid(row=1, column=1)
entry02.insert(0, deposit.get())


# interest rate
mylabel03 = tk.Label(frame01, text="           INTEREST RATE(%):", font=("Arial", txtsize), padx=padding, pady=padding)
mylabel03.grid(row=3, column=0)
entry03 = tk.Entry(frame01, font=("Arial", txtsize), bd=padding)
entry03.grid(row=3, column=1)
entry03.insert(0, "Enter Interest Rate")


# duration of mortgage
mylabel04 = tk.Label(frame01, text="             DURATION (Years):", font=("Arial", txtsize), padx=padding, pady=padding)
mylabel04.grid(row=4, column=0)
entry04 = tk.Entry(frame01, font=("Arial", txtsize), bd=padding)
entry04.grid(row=4, column=1)
entry04.insert(0, "Enter Duration")


###### frame02 for the outputs #####
frame02 = tk.LabelFrame(main, text="MORTGAGE REPAYMENT DETAILS", padx=fpadding+5, pady=fpadding)
frame02.pack(padx=fpadext, pady=fpadext)

# mortgage value
mylabel05 = tk.Label(frame02, text=" MORTGAGE VALUE(£/$/€): ",  font=("Arial", txtsize), padx=padding, pady=padding)
mylabel05.grid(row=0, column=0)
#mylabel05b = tk.Label(frame02, bg="white", text="TO BE CALCULATED", font=("Arial", txtsize), padx=padding, pady=padding)
#mylabel05b.grid(row=0, column=1)
entry05 = tk.Entry(frame02, font=("Arial", txtsize), bd=padding)
entry05.grid(row=0, column=1)
entry05.insert(0, "To be Calculated")

# monthly payment
mylabel06 = tk.Label(frame02, text="MONTHLY PAYMENT(£/$/€): ", font=("Arial", txtsize), padx=padding, pady=padding)
mylabel06.grid(row=1, column=0)
#mylabel06b = tk.Label(frame02, bg="white", text="TO BE CALCULATED", font=("Arial", txtsize), padx=padding, pady=padding)
#mylabel06b.grid(row=1, column=1)
entry06 = tk.Entry(frame02, font=("Arial", txtsize), bd=padding)
entry06.grid(row=1, column=1)
entry06.insert(0, "To be Calculated")


##### frame03 for calculation and closing #####
frame03 = tk.LabelFrame(main, text="BUTTONS", padx=fpadding+17, pady=fpadding-15)
frame03.pack(padx=fpadext, pady=fpadext)

# close button
button_close = tk.Button(frame03, text="DESTROY", width=fsizeW, height=fsizeH, command=main.destroy, padx=padding, pady=padding)
button_close.grid(row=1, column=0)

# calculation button
button_calc = tk.Button(frame03, text="CALCULATE", width=fsizeW, height=fsizeH, command=mortgage, padx=padding, pady=padding)
button_calc.grid(row=0, column=0)

# calculation save
button_save = tk.Button(frame03, text="SAVE", width=fsizeW, height=fsizeH, command=datasave, padx=padding, pady=padding)
button_save.grid(row=0, column=1)

# calculation plot
button_plot = tk.Button(frame03, text="PLOT", width=fsizeW, height=fsizeH, padx=padding, pady=padding)
button_plot.grid(row=1, column=1)


##### formula image placement #####
# frame04 = tk.LabelFrame(main, padx=fpadding+17, pady=fpadding, text="AMMORTIZATION")
# frame04.pack(padx=fpadext, pady=fpadext)


# formula_imag = ImageTk.PhotoImage(Image.open("formula_piccolo.jpg"))
# lab_img = tk.Label(frame04, image=formula_imag)
# lab_img.pack()

# main.after(1000, mortgage(deposit.get(), house.get()))

main.mainloop()


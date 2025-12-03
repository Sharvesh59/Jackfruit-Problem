#let the cooking begin
import customtkinter as rct
from customtkinter import CTkToplevel, CTkEntry, CTkLabel
import os
import csv
import email_testing
from CTkMessagebox import CTkMessagebox
from PIL import Image,ImageGrab
from datetime import date, timedelta
import random

#------------------- base code ----------------------------------------
app = rct.CTk()   #defines the root of the application
app.title("Vitela Hospitals")
screen_width = app.winfo_screenwidth()
screen_height = app.winfo_screenheight()
app.geometry(f"{screen_width}x{screen_height}+0+0")

#--------logo and trademark placing--------------------------
logo = Image.open("logo.png")
logo_rct_main = rct.CTkImage(light_image=logo, dark_image=logo, size=(500, 280))
logo_rct=rct.CTkImage(light_image=logo, dark_image=logo, size=(200, 110))
logo_label_main=CTkLabel(app,image=logo_rct_main,text="")
logo_label_main.place(x=410,y=1)
patent = Image.open("transparent_patent.png")
patent_rct = rct.CTkImage(light_image=patent, dark_image=patent, size=(screen_width-127, 44))
patent_label=CTkLabel(app,image=patent_rct,text="")
patent_label.place(relx=0.5,rely=0.981,anchor="s")
contact = Image.open("contact and legal information.png")
contact_rct = rct.CTkImage(light_image=contact, dark_image=contact, size=(274, 86))
contact_label=CTkLabel(app,image=contact_rct,text="")
contact_label.place(x=1077,y=21)

#----------------------------------------------------------------

app.grid_rowconfigure(0, weight=1)
app.grid_columnconfigure(0, weight=1)
for i in range(1,22):
    app.grid_rowconfigure(i, weight=1)

#--------------------------username workaround-------------------------------
onetime_email=""

#---------------------- sign up and sign in pages-----------------------
def sign_in_page():

    signin=CTkToplevel(app)
    signin.title("Sign in page")
    signin.geometry(f"{screen_width}x{screen_height}+0+0")
    signin.lift()
    signin.grab_set()
    #----------------logo for subsequent pages-----------------------
    logo_label = CTkLabel(signin, image=logo_rct, text="")
    logo_label.place(x=1100,y=50)
    gmail_txt=rct.CTkLabel(signin,text="Gmail ID:",font=("HP Simplified",50))
    passwd_txt=rct.CTkLabel(signin,text="Password:",font=("HP Simplified",50))
    signin.grid_rowconfigure(0, weight=1)
    for i in range(1, 21):
        signin.grid_rowconfigure(i, weight=1)
    gmail_txt.grid(row=8, column=0,padx=59)
    passwd_txt.grid(row=10, column=0,padx=59)
    gmail=CTkEntry(signin,font=("HP Simplified",35),width=590)
    gmail.grid(row=8, column=1)
    password=CTkEntry(signin,font=("HP Simplified",35),width=590)
    password.grid(row=10, column=1)

    def fraud_check():

        global onetime_email  # -------------------------workaround for global-----------------
        flag_uservalidity=False
        if password.get()=="" or gmail.get()=="":
            CTkMessagebox(title="ERROR",message="Empty entry box found !",icon="warning")
        elif "@gmail.com" not in gmail.get():
            CTkMessagebox(title="ERROR", message="Enter a valid gmail address !", icon="warning")
        else:
            with open("Patients.csv","r",newline="") as f:
                reader=csv.reader(f)
                for row in reader:
                    if row[3]==gmail.get() and row[4]==password.get():
                        # -------------------------workaround for global-----------------
                        onetime_email = gmail.get()
                        # -------------------------------------------------------------
                        flag_uservalidity=True
                        department_selection(signin)
        if not flag_uservalidity:
            CTkMessagebox(title="ERROR", message="Invalid username or password. Please try again", icon="cancel")


    submit_btn = rct.CTkButton(signin, width=100, height=50, font=("HP Simplified", 30), text="Submit",
                               fg_color="#191970", corner_radius=3180, text_color="#F5FAFF", command=fraud_check)
    submit_btn.grid(row=12, column=2, padx=(159, 10))






def sign_up_page():

    signup=CTkToplevel(app)
    signup.title("Sign up")
    signup.geometry(f"{screen_width}x{screen_height}+0+0")
    signup.grab_set()
    signup.lift()
    logo_label = CTkLabel(signup, image=logo_rct, text="")
    logo_label.place(x=1100, y=50)
    signup.grid_rowconfigure(0, weight=1)
    name_txt=rct.CTkLabel(signup,text="Name:",font=("HP Simplified",50))
    age_txt = rct.CTkLabel(signup, text="Age:", font=("HP Simplified", 50))
    blood_txt = rct.CTkLabel(signup, text="Blood Group:", font=("HP Simplified", 50))
    gmail_txt = rct.CTkLabel(signup, text="Gmail ID:", font=("HP Simplified", 50))
    for i in range(1, 21):
        signup.grid_rowconfigure(i, weight=1)
    name_txt.grid(row=9, column=0,padx=59,pady=44)
    age_txt.grid(row=10, column=0,padx=59,pady=44)
    blood_txt.grid(row=11, column=0,padx=59,pady=44)
    gmail_txt.grid(row=12, column=0,padx=59,pady=44)
    name_inp=CTkEntry(signup,font=("HP Simplified",35),width=590)
    name_inp.grid(row=9, column=1)
    age_inp=CTkEntry(signup,font=("HP Simplified",35),width=590)
    age_inp.grid(row=10, column=1)
    blood_inp=CTkEntry(signup,font=("HP Simplified",35),width=590)
    blood_inp.grid(row=11, column=1)
    gmail_inp = CTkEntry(signup, font=("HP Simplified", 35), width=590)
    gmail_inp.grid(row=12, column=1)
    def fraud_check():

        global onetime_email
        #-------to get the input from entry boxes , simply get() it , get it ?---------
        name=name_inp.get()
        age=age_inp.get()
        blood=blood_inp.get()
        gmail=gmail_inp.get()
        onetime_email=gmail
        patient_details=[name,age,blood,gmail]

        if name=="" or age=="" or blood=="" or gmail=="":
            CTkMessagebox(title="ERROR",message="Empty entry box found !",icon="warning")
        elif "@gmail.com" not in gmail:
            CTkMessagebox(title="ERROR", message="Gmail must contain @gmail.com!", icon="warning")
        elif blood:
            if blood not in ["A+ve","A-ve","B+ve","B-ve","AB+ve","AB-ve","O+ve","O-ve"]:
                CTkMessagebox(title="ERROR", message="Blood group doesn't exist", icon="warning")
        elif gmail:
            with open("Patients.csv", "r", newline="") as f:
                reader = csv.reader(f)
                for row in reader:
                    if row[3] == gmail:
                        CTkMessagebox(title="ERROR", message="Email is already taken!", icon="cancel")
        elif age:
            try:
                age=int(age)
                OTP_page(signup,patient_details)  #argument is taken as signup cuz it'll be deleted once otp opens
            except:
                CTkMessagebox(title="ERROR", message="Enter numerical value for age!", icon="warning")

    submit_btn = rct.CTkButton(signup, width=100, height=50, font=("HP Simplified", 30), text="Submit",
                               fg_color="#191970", corner_radius=3180, text_color="#F5FAFF", command=fraud_check)
    submit_btn.grid(row=12, column=2, padx=(159, 10))









signin_btn=rct.CTkButton(app,width=350,height=100,font=("HP Simplified",60),text="Sign-In",fg_color="#191970",corner_radius=3180,text_color = "#F5FAFF",command=sign_in_page)
signin_btn.grid(row=13, column=0)
signup_btn=rct.CTkButton(app,text="Sign up if account doesn't exist",font=("HP Simplified",20),fg_color="transparent",anchor="r",hover=False,command=sign_up_page)
signup_btn.grid(row=14, column=0)


#-----------------------password generation and confirmation--------------------------------

def otpcheck_password(window,details,gen_otp): #previous window to be destroyed + details to be appended will be taken from sign_up page
    OTP=otp_inp.get()
    if OTP==gen_otp:
        passwd=CTkToplevel(app)
        passwd.title("Password Generation")
        passwd.geometry(f"{screen_width}x{screen_height}+0+0")
        passwd.grab_set()
        passwd.lift()
        window.destroy()
        logo_label = CTkLabel(passwd, image=logo_rct, text="")
        logo_label.place(x=1100, y=50)
        passwd_inp=CTkEntry(passwd,font=("HP Simplified",35),width=590)
        passwd_txt=CTkLabel(passwd,text="Enter Password:", font=("HP Simplified", 35))
        passwd_txt.pack(pady=(200,20))
        passwd_inp.pack(pady=10)
        confirmpasswd_txt=CTkLabel(passwd,text="Confirm Password:", font=("HP Simplified", 35))
        confirmpasswd_txt.pack(pady=20)
        confirmpasswd_inp=CTkEntry(passwd,font=("HP Simplified",35),width=590)
        confirmpasswd_inp.pack(pady=20)

        def blunder_check():
            if confirmpasswd_inp.get()=="" or passwd_inp.get()=="":
                CTkMessagebox(title="Password Confirmation",message="Enter a password and confirm it!",icon="warning")
            elif confirmpasswd_inp.get()!=passwd_inp.get():
                CTkMessagebox(title="Password Confirmation",message="Passwords do not match!",icon="warning")
            elif confirmpasswd_inp.get()==passwd_inp.get():


#--------------------------------adding more records to the patient csv ----------------------------------


                details.append(passwd_inp.get()) #the FINAL patient_details that will be in the csv
                with open("Patients.csv", "a", newline="") as f:
                    writer = csv.writer(f)
                    writer.writerow(details)
                department_selection(passwd)



        submit_btn = rct.CTkButton(passwd, width=100, height=50, font=("HP Simplified", 30), text="Submit",
                                   fg_color="#191970", corner_radius=3180, text_color="#F5FAFF",
                                   command=blunder_check)
        submit_btn.pack(pady=10)


    else:
        CTkMessagebox(title="ERROR",
                      message="Wrong OTP!",
                      icon="cancel")

def limit_char(event):
    # If text is longer than 5 chars, delete the rest ,CHAT GPT-FIED TEXT
    if len(otp_inp.get()) > 4:
        otp_inp.delete(4,"end")

 #----------------------------------OTP window (+smtplib usage)-------------------------------------------------------


def OTP_page(signup,details):
    patient_details=details #added just for safety sake
    receiver=patient_details[3]
    generated_otp= email_testing.send_otp(receiver)
    otp=CTkToplevel(app)
    otp.title("OTP Confirmation")
    otp.geometry(f"{screen_width}x{screen_height}+0+0")
    otp.grab_set()
    otp.lift()
    signup.destroy()
    logo_label = CTkLabel(otp, image=logo_rct, text="")
    logo_label.place(x=1100, y=50)
    global otp_inp
    otp_inp=CTkEntry(otp,font=("HP Simplified",35),width=318,justify="center")
    otp.rowconfigure(0, weight=1)
    otp.columnconfigure(0, weight=1)
    otp_txt = CTkLabel(otp, text="Enter OTP:", font=("HP Simplified", 50))
    otp_txt.pack(expand=True,anchor="s")
    otp_inp.pack(anchor="n",expand=True,pady=30)
    submit_btn = rct.CTkButton(otp, width=100, height=50, font=("HP Simplified", 30), text="Submit",
                               fg_color="#191970", corner_radius=3180, text_color="#F5FAFF",
                               command=lambda:otpcheck_password(otp,patient_details,generated_otp))
    submit_btn.pack(expand=True,anchor="n",pady=30)
    otp_inp.bind("<KeyRelease>", limit_char)



#-------------------------department selector-----------------------------------------------

def department_selection(window):
    dept=CTkToplevel(app)
    dept.title("Department Selection")
    dept.geometry(f"{screen_width}x{screen_height}+0+0")
    dept.grab_set()
    dept.lift()
    window.destroy()
    logo_label = CTkLabel(dept, image=logo_rct, text="")
    logo_label.place(x=1100, y=50)
    optionbox=rct.CTkOptionMenu(dept,width=500,height=100,values= [
    "General Medicine Department",
    "Cardiology Department",
    "Neurology Department",
    "Orthopedics Department",
    "Pediatrics Department",
    "Gynecology & Obstetrics Department",
    "Dermatology Department",
    "Ophthalmology Department",
    "ENT (Ear, Nose, Throat) Department",
    "Psychiatry Department",
    "Urology Department",
    "Gastroenterology Department",
    "Oncology Department",
    "Pulmonology Department",
    "Nephrology Department",
    "General Surgery Department"],fg_color="#191970",font=("HP Simplified",30),dropdown_font=("HP Simplified",30))
    optionbox.pack(expand=True,anchor="n",pady=(159,10))
    submit_btn = rct.CTkButton(dept, width=100, height=50, font=("HP Simplified", 30), text="Submit",
                               fg_color="#191970", corner_radius=3180, text_color="#F5FAFF",
                               command=lambda: time_slot_selection(dept,optionbox))
    submit_btn.pack(expand=True,anchor="n",pady=30) #research about expand=True


#-------------------------------------------final appointment window------------------------------------------
def download_appointment(window):
    try:
        x = window.winfo_rootx()
        y = window.winfo_rooty()
        w = x + window.winfo_width()
        h = y + window.winfo_height()

        img = ImageGrab.grab(bbox=(x, y, w, h))
        img.save("vitela appointment.png")
        success_txt=CTkLabel(window,text="Appointment downloaded successfully!\nYou can close the window now",font=("Arial", 20),text_color="#000000",justify="left")
        success_txt.place(relx=0.83,rely=0.95,anchor="s")
    except:
        CTkMessagebox(window,icon="cancel",message="Download failed,try again",title="ERROR")

def final_appointment(docname,myslot):

    appoint=CTkToplevel(app)
    appoint.title("Appointment Window")
    appoint.geometry(f"{screen_width}x{screen_height}+0+0")
    appoint.configure(fg_color="#FFFFFF")
    appoint.grab_set()
    appoint.lift()
    logo_label = CTkLabel(appoint, image=logo_rct, text="")
    logo_label.place(x=1100, y=50)

    #so.... the name of the user,doctor,appointment time,today's date , consultation fee is required
    patient_name_found = "Unknown"
    with open("Patients.csv", "r", newline="") as f2:
        read_patient = csv.reader(f2)
        for rec in read_patient:
            if rec[3] == onetime_email:
                patient_name_found = rec[0]
                break

    with open("Doctor.csv","r",newline="") as f1:
        reader=csv.reader(f1)

        for row in reader:
            if row[0]==docname:

                token_no = ""
                for j in range(4):
                    token_no = token_no + chr(random.randint(65, 90))
                token_no = token_no + "-" + str(random.randint(100, 999))
                token_label=CTkLabel(appoint, text=f"Token No. : {token_no}",width=200, height=50, font=("HP Simplified", 50),text_color="#000000")
                token_label.pack(padx=10, pady=(159,15),anchor="center")


                name_txt = CTkLabel(appoint, text=f"Patient Name : {patient_name_found}", width=200, height=50,
                                            font=("HP Simplified", 50), text_color="#000000")
                name_txt.pack(padx=10, pady=15, anchor="center")


                dr_label=CTkLabel(appoint, text=f"Doctor Name : {docname}",width=200, height=50, font=("HP Simplified", 50),text_color="#000000")
                dr_label.pack(padx=10, pady=15,anchor="center")

                date1 = date.today() + timedelta(days=1)
                date1 = date1.strftime("%d-%m-%Y")
                date_label = CTkLabel(appoint, text=f"Date : {date1}", width=200, height=50,font=("HP Simplified", 50), text_color="#000000")
                date_label.pack(padx=15, pady=10,anchor="center")

                time_label=CTkLabel(appoint, text=f"Time : {myslot}", width=200, height=50,font=("HP Simplified", 50),text_color="#000000")
                time_label.pack(padx=15, pady=10,anchor="center")

                consultation_fee=0
                if row[1]=="Senior Resident":
                    consultation_fee=1000
                elif row[1]=="Attending Physician":
                    consultation_fee=800
                elif row[1]=="Junior Resident":
                    consultation_fee=500
                elif row[1]=="Senior Consultant":
                    consultation_fee=1200
                elif row[1]=="Head of Department":
                    consultation_fee=1500
                fee_label=CTkLabel(appoint, text=f"Consultation Fee : ₹{consultation_fee}",width=200, height=50, font=("HP Simplified", 50),text_color="#000000")
                fee_label.pack(padx=10, pady=15,anchor="center")

                appoint_btn = rct.CTkButton(appoint, width=100, height=50, font=("HP Simplified", 30), text="Download",
                                           fg_color="#191970", corner_radius=3180, text_color="#F5FAFF",
                                           command=lambda: download_appointment(appoint))
                appoint_btn.place(relx=0.89,rely=0.86,anchor="s")

                # senior consultant - 1200 , hod -1500 ,attending physician-800 ,junior resident - 500 ,senior resident-1000

                token_dict={"Doctor":docname,"Consultation Fee":consultation_fee,"Date":date1,"Slot":myslot}
                pat_csv_modification(token_dict)

#-----------------------doctor csv modification + patient csv modification--------------------------


def doc_csv_modification(myslot,docname):
    with open("Doctor.csv","r",newline="") as f1,open("Temp.csv","w",newline="") as f2:
        writer=csv.writer(f2)
        reader=csv.reader(f1)
        fieldnames=next(reader) #row in the form of list (here first row) GPT help
        writer.writerow(fieldnames)
        for row in reader:
            if docname==row[0]:
                modified_slots=(row[3]).split(";")
                for i in range(len(modified_slots)):
                    if modified_slots[i]==myslot:
                        modified_slots[i]="appointment already booked"

                row[3]=";".join(modified_slots)
                writer.writerow(row)
            else:
                writer.writerow(row)
    os.remove("Doctor.csv")
    os.rename("Temp.csv","Doctor.csv")
    final_appointment(docname,myslot)

def pat_csv_modification(pat_dict):
    with open("Patients.csv","r",newline="") as f1,open("Temp.csv","w",newline="") as f2:
        writer=csv.writer(f2)
        reader=csv.reader(f1)
        for row in reader:
            if row[3]==onetime_email:
                if len(row)==5:
                    row.append(pat_dict)
                elif len(row)==6:
                    row[5]=pat_dict
                writer.writerow(row)
            else:
                writer.writerow(row)
    os.remove("Patients.csv")
    os.rename("Temp.csv","Patients.csv")

#--------------------time slot---------------------------------------------

def time_slot_selection(window,optionbox):
    timeslot=CTkToplevel(app)
    timeslot.title("Time Slot")
    timeslot.geometry(f"{screen_width}x{screen_height}+0+0")
    timeslot.grab_set()
    timeslot.lift()
    window.destroy()
    department=optionbox.get()
    logo_label = CTkLabel(timeslot, image=logo_rct, text="")
    logo_label.place(x=1100, y=50)
    with open("Doctor.csv","r",newline="") as doc:
        reader = csv.reader(doc)
        line1=doc.readline()   #line 1 has the headers , so were gonna skip over this line

        i=0
        for rec in reader:
                if rec[2]==department:
                    free_doc_text=CTkLabel(timeslot, width=500, height=60, font=("HP Simplified", 40),
                                    text=f"{rec[0]}\n-{rec[1]} , {rec[2]}", justify="left")
                    free_doc_text.place(x=5,y=(259*i)+5)
                    freedoc_btns = []
                    free_slots=(rec[3]).split(";")
                    for slot in free_slots:
                        if slot!="appointment already booked":
                            free_doc_btn=rct.CTkButton(timeslot, width=100, height=40,text=slot,fg_color="#191970",command=lambda s=slot ,name=rec[0]: doc_csv_modification(s,name)) # s=slot defines a private value for each slot , its to create different button names rather than just the final slot value
                            freedoc_btns.append(free_doc_btn)
                    j=0
                    for btn in freedoc_btns:
                        btn.place(x=15+(j*159),y=(177*(1.39*i))+159)
                        j=j+1


                    i = i + 1







app.mainloop()




















































































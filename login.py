import streamlit as st 


st.title("Login/Signup")
#st.divider()
choice = st.tabs(["Login","Signup"])

#function การแจ้งเตือน
@st.dialog("Login_Validation")
def login_validation(usr,passw):
    if usr =="" or passw =="":
        st.error("Login field!")
    else:
        st.success("Login complete")
        
@st.dialog("Signup_Validation")        
def  signup_validation(mai,usr,newpass,conpass,phon):
    if mai =="" or usr =="" or newpass == "" or conpass =="" or phon == "":
        st.error("ท่านกรอกข้อมูลไม่ครบ")
    elif len(newpass) <8 :
        st.error("รหัสผ่านต้องมี 8 ตัวอักษร")
    elif conpass != newpass :
        st.error("รหัสผ่านไม่ตรงกัน")
    else:
        st.success("สมัครสมาชิกเรียบร้อย")

with choice[0]:
    email = st.text_input("Email")
    password = st.text_input("Password",type="password")
    col1,col2,col3 = st.columns([1,6.6,2])
    with col1:
        if st.button("Login",key="Email",type="primary"):
            login_validation(email,password)
        
    with col2:
        submit =st.button("continue with Google",key="Google",type="secondary",icon=":material/mail:")
    
    with col3:
        forget = st.button("Forget Password")
    
    if forget:
        st.info("ระบบลืมรหัสผ่าน (สามารถเชื่อมไปหน้าตั้งรหัสใหม่ หรือแจ้งวิธีรับรหัส)")
            
with choice[1]:
    new_email = st.text_input("New Email")
    new_user = st.text_input("User Name")
    new_password = st.text_input("New Password",type="password")
    confirm = st.text_input("Confirm Password",type="password")
    phone = st.text_input("Phone Number")
    if st.button("Signup",type="primary"):
        signup_validation(new_email,new_email,new_password,confirm,phone)
    

    

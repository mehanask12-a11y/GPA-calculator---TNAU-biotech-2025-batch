import streamlit as st

st.title("GPA Calculator - BIOtech 2025 batch")
st.write("Enter your marks for 100 and get your CGPA")

# Tabs for clean navigation
tab1, tab2, tab3 = st.tabs(["Semester 1", "Semester 2", "CGPA OF 1 YEAR"])

with tab1:
    st.subheader("Semester 1 Marks")
    # Get mark 
    mark_BTB101 =st.number_input("Enter Total mark [BTB 101]:")
    mark_BTB102 =st.number_input("Enter Total mark [BTB 102]:")
    mark_BTB103 =st.number_input("Enter Total mark [BTB 103]:")
    mark_GPB111 =st.number_input("Enter Total mark [GPB 111]:")
    mark_MAT101 =st.number_input("Enter Total mark [MAT 101]:")
    mark_AGR101 =st.number_input("Enter Total mark [AGR 101]:")
    mark_AEX101 =st.number_input("Enter Total mark [AEX 101]:")
    mark_SECTAM121ENG121 =st.number_input("Enter Total mark [SEC 1 TAM or ENG]:")
    mark_SECPTC =st.number_input("Enter Total mark [SEC 2 PTC]:")

    # Divide by 10 and get grade point
    GP_BTB101 = mark_BTB101/10
    GP_BTB102 = mark_BTB102/10
    GP_BTB103 = mark_BTB103/10
    GP_GPB111 = mark_GPB111/10
    GP_MAT101 = mark_MAT101/10
    GP_AGR101 = mark_AGR101/10
    GP_AEX101 = mark_AEX101/10
    GP_SECTAM121ENG121 = mark_SECTAM121ENG121/10
    GP_SECPTC = mark_SECPTC/10
 

    # multiply grade point and credits and get credit point
    CP_BTB101 = GP_BTB101*2
    CP_BTB102 = GP_BTB102*3
    CP_BTB103 = GP_BTB103*2
    CP_GPB111 = GP_GPB111*3
    CP_MAT101 = GP_MAT101*1
    CP_AGR101 = GP_AGR101*3
    CP_AEX101 = GP_AEX101*2
    CP_SECTAM121ENG121 = GP_SECTAM121ENG121*2
    CP_SECPTC = GP_SECPTC*2


    raw_CPS1 =[CP_BTB101,CP_BTB102,CP_BTB103,CP_GPB111,CP_MAT101,CP_AGR101,CP_AEX101,CP_SECTAM121ENG121,CP_SECPTC]
    CPS1 = [round (x,2) for x in raw_CPS1]

    # add all Credit points 
    CCPS1 = sum(CPS1)

    #create total Cumulative credits
    CC1 =float(20)

    #Calculate GPA
    if st.button("Calculate GPA SEM 1",type="primary"):
        GPA = round(CCPS1/CC1,2)
        st.info(f"Credit Points list: {CPS1}")
        st.info(f"Cumaltive credit point:{CCPS1}")
        st.metric(label="GPA", value=f"{GPA} / 10.0")
     
with tab2:
    st.subheader("Semester 2 Marks") 

    # Get mark 
    mark_AEX103 =st.number_input("Enter Total mark [AEX103]:")
    mark_BTB104 =st.number_input("Enter Total mark [BTB 104]:")
    mark_ENS101 =st.number_input("Enter Total mark [ENS101]:")
    mark_GPB112 =st.number_input("Enter Total mark [GPB 112]:")
    mark_AGM111 =st.number_input("Enter Total mark [AGM111]:")
    mark_SECBIF121 =st.number_input("Enter Total mark [BIF121]:")
    mark_SECBTB122 =st.number_input("Enter Total mark [BTB122]:")

    # Divide by 10 and get grade point
    GP_AEX103 = mark_AEX103/10
    GP_BTB104 = mark_BTB104/10
    GP_ENS101 = mark_ENS101/10
    GP_GPB112 = mark_GPB112/10
    GP_AGM111 = mark_AGM111/10
    GP_SECBIF121 = mark_SECBIF121/10
    GP_SECBTB122 = mark_SECBTB122/10

    # multiply grade point and credits and get credit point
    CP_AEX103 = GP_AEX103*2
    CP_BTB104 = GP_BTB104*3
    CP_ENS101 = GP_ENS101*3
    CP_GPB112 = GP_GPB112*3
    CP_AGM111 = GP_AGM111*3
    CP_SECBIF121 = GP_SECBIF121*2
    CP_SECBTB122 = GP_SECBTB122*2

    raw_CPS2 =[CP_AEX103,CP_BTB104,CP_ENS101,CP_GPB112,CP_AGM111,CP_SECBIF121,CP_SECBTB122]
    CPS2 = [round (x,2) for x in raw_CPS2]

    # add all Credit points 
    CCPS2 = sum(CPS2)

    #create total Cumulative credits
    CC2 =float(18)

    
    #Calculate GPA
    if st.button("Calculate GPA SEM 2",type="primary"):
        GPA = round(CCPS2/CC2,2)
        st.info(f"Credit Points list: {CPS2}")
        st.info(f"Cumaltive credit point:{CCPS2}")
        st.metric(label="GPA", value=f"{GPA} / 10.0")

with tab3:
    st.subheader("CGPA OF 1 YEAR")
    
    # sum of all credit points of 2 semesters
    SCPS=round(CCPS1+CCPS2,2)


    #calculate CGPA
    if st.button("Calculate CGPA 1 YEAR ",type="primary"):
        if CCPS1 == 0 or CCPS2 == 0:
            st.warning("Please enter marks for both Semester 1 and Semester 2")
        else:
            CGPA1 = round(SCPS / 38, 2)
            st.info(f"Cumalative credit points of Sem 1 and 2:{CCPS1 ,CCPS2}")
            st.info(f"Cumlative credit points of 1 and 2 semester: {SCPS}")
            st.info(f"cumative credit points of 1 and 2 semester:{"20,18"}
            st.metric(label="CGPA 1st YEAR", value=f"{CGPA1} / 10.0")
        
        
        
    
  

 

    

    



    
   


    

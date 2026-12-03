print("Stage 1: Data Exploration")

print("\nQ1: Loading 6 datasets")

import pandas as pd
appointments_df = pd.read_csv("Appointments.csv")
date_df = pd.read_csv("Date_Table.csv")
doctors_df = pd.read_csv("Doctors.csv")
hospitals_df = pd.read_csv("Hospitals.csv")
patients_df = pd.read_csv("Patients.csv")
treatments_df = pd.read_csv("Treatments.csv")
print("\nDatasets successfully imported")

print("\nAppointments First 10 Rows")
print(appointments_df.head(10))
print("\nAppointments Last 10 Rows")
print(appointments_df.tail(10))

print("\nDate First 10 Rows")
print(date_df.head(10))
print("\nDate Last 10 Rows")
print(date_df.tail(10))

print("\nDoctors First 10 Rows")
print(doctors_df.head(10))
print("\nDoctors Last 10 Rows")
print(doctors_df.tail(10))

print("\nHospitals First 10 Rows")
print(hospitals_df.head(10))
print("\nHospitals Last 10 Rows")
print(hospitals_df.tail(10))

print("\nPatients First 10 Rows")
print(patients_df.head(10))
print("\nPatients Last 10 Rows")
print(patients_df.tail(10))

print("\nTreatments First 10 Rows")
print(treatments_df.head(10))
print("\nAppointments Last 10 Rows")
print(treatments_df.tail(10))

print("\nQ2: Shape, columns, and data types for every dataset")

print("\n1) Appointments Dataframe")
print("\nShape (rows, column):", appointments_df.shape)
print("\nColumns")
print(appointments_df.columns)
print("\nData Types")
appointments_df.info()

print("\n2) Date Dataframe")
print("\nShape (rows, column):", date_df.shape)
print("\nColumns")
print(date_df.columns)
print("\nData Types")
date_df.info()

print("\n3) Doctors Dataframe")
print("\nShape (rows, column):", doctors_df.shape)
print("\nColumns")
print(doctors_df.columns)
print("\nData Types")
doctors_df.info()

print("\n4) Hospitals Dataframe")
print("\nShape (rows, column):", hospitals_df.shape)
print("\nColumns")
print(hospitals_df.columns)
print("\nData Types")
hospitals_df.info()

print("\n5) Patients Dataframe")
print("\nShape (rows, column):", patients_df.shape)
print("\nColumns")
print(patients_df.columns)
print("\nData Types")
patients_df.info()

print("\n6) Treatments Dataframe")
print("\nShape (rows, column):", treatments_df.shape)
print("\nColumns")
print(treatments_df.columns)
print("\nData Types")
treatments_df.info()

print("\nQ3: Descriptive statistics")

print("\n1) Appointments Dataframe")
print(appointments_df.describe())

print("\n2) Date Dataframe")
print(date_df.describe())

print("\n3) Doctors Dataframe")
print(doctors_df.describe())

print("\n4) Hospitals Dataframe")
print(hospitals_df.describe())

print("\n5) Patients Dataframe")
print(patients_df.describe())

print("\n6) Treatments Dataframe")
print(treatments_df.describe())

print("\nQ4: Number of missing values in each column")

print("\n1) Appointments Dataframe")
print(appointments_df.isnull().sum())

print("\n2) Date Dataframe")
print(date_df.isnull().sum())

print("\n3) Doctors Dataframe")
print(doctors_df.isnull().sum())

print("\n4) Hospitals Dataframe")
print(hospitals_df.isnull().sum())

print("\n5) Patients Dataframe")
print(patients_df.isnull().sum())

print("\n6) Treatments Dataframe")
print(treatments_df.isnull().sum())

print("\nQ5: Number of duplicates in each dataset")

print("\nAppointments Dataframe:", appointments_df.duplicated().sum())
print("Date Dataframe:", date_df.duplicated().sum())
print("Doctors Dataframe:", doctors_df.duplicated().sum())
print("Hospitals Dataframe:", hospitals_df.duplicated().sum())
print("Patients Dataframe:", patients_df.duplicated().sum())
print("Treatments Dataframe:", treatments_df.duplicated().sum())

print("\nStage 2: Data Cleaning")

print("\nQ6: Converting the date-related columns")

appointments_df["Appointment_Date"] = pd.to_datetime(appointments_df["Appointment_Date"])
patients_df["Registration_Date"] = pd.to_datetime(patients_df["Registration_Date"])
print("\nDate conversion complete")

print("\nQ7: Handling missing values")

appointments_df["Appointment_Type"] = appointments_df["Appointment_Type"].fillna(appointments_df["Appointment_Type"].mode()[0])
patients_df = patients_df.dropna(subset=["City"])
treatments_df["Treatment_Cost"] = treatments_df["Treatment_Cost"].fillna(treatments_df["Treatment_Cost"].median())
print("\n3 blank cells solved")

print("\nQ8: Removing duplicates from all datasets")

appointments_df = appointments_df.drop_duplicates()
treatments_df = treatments_df.drop_duplicates()
print("\n2 duplicates deleted")

print("\nQ9: Standardising text-based columns")

appointments_df["Appointment_Type"] = appointments_df["Appointment_Type"].str.strip().str.title()
appointments_df["Appointment_Status"] = appointments_df["Appointment_Status"].str.strip().str.title()
doctors_df["Specialization"] = doctors_df["Specialization"].str.strip().str.title()
hospitals_df["Region"] = hospitals_df["Region"].str.strip().str.title()
hospitals_df["Hospital_Type"] = hospitals_df["Hospital_Type"].str.strip().str.title()
patients_df["Gender"] = patients_df["Gender"].str.strip().str.title()
patients_df["City"] = patients_df["City"].str.strip().str.title()
patients_df["Patient_Category"] = patients_df["Patient_Category"].str.strip().str.title()
treatments_df["Treatment_Type"] = treatments_df["Treatment_Type"].str.strip().str.title()
treatments_df["Treatment_Status"] = treatments_df["Treatment_Status"].str.strip().str.title()
print("\nText standardised")

print("\nStage 3: Data Integration")

print("\nQ10: Merging the Appointments and Patients datasets")

master_df = pd.merge(appointments_df, patients_df, on = "Patient_ID", how = "left")
print("\nMerging complete")

print("\nQ11: Merging the master_df and Doctors datasets")

master_doctors = pd.merge(master_df, doctors_df, on = "Doctor_ID", how = "left")
print("\nMerging complete")

print("\nQ12: Merging the master_df and Hospitals datasets")

master_hospitals = pd.merge(master_df, hospitals_df, on = "Hospital_ID", how = "left")
print("\nMerging complete")

print("\nQ13: Creating a master datasets")

#Using the master_doctors from Q11
master_dh = pd.merge(master_doctors, hospitals_df, on = "Hospital_ID", how = "left")
final_master = pd.merge(master_dh, treatments_df, on = "Appointment_ID", how = "left")
print("\nAll 5 datasets merged")

print("\nStage 4: Business Analysis")

print("\nQ14: Total appointments & total revenue")

import numpy as np
total_apps = np.size(appointments_df["Appointment_ID"])
print("\nTotal Appointments:", total_apps)
final_master["Total_Revenue"] = final_master["Consultation_Fee"] + final_master["Treatment_Cost"]
print("Total Revenue:", np.sum(final_master["Total_Revenue"]))

print("\nQ15: Total revenue by hospital (descending)")

hospital_sales = final_master.groupby("Hospital_Name")["Total_Revenue"].sum().reset_index().sort_values(by = "Total_Revenue", ascending = False)
print()
print(hospital_sales.to_string(index = False))

print("\nQ16: Total revenue by region (descending)")

region_sales = final_master.groupby("Region")["Total_Revenue"].sum().reset_index().sort_values(by = "Total_Revenue", ascending = False)
print()
print(region_sales.to_string(index = False))

print("\nQ17: Total revenue by specialisation (descending)")

special_sales = final_master.groupby("Specialization")["Total_Revenue"].sum().reset_index().sort_values(by = "Total_Revenue", ascending = False)
print()
print(special_sales.to_string(index = False))

print("\nQ18: Total revenue by patient category (descending)")

patient_sales = final_master.groupby("Patient_Category")["Total_Revenue"].sum().reset_index().sort_values(by = "Total_Revenue", ascending = False)
print()
print(patient_sales.to_string(index = False))

print("\nQ19: Top 10 doctors by revenue")

doctor_sales = final_master.groupby("Doctor_Name")["Total_Revenue"].sum().reset_index().sort_values(by = "Total_Revenue", ascending = False)
print()
print(doctor_sales.head(10).to_string(index = False))

print("\nQ20: Revenue by treatment type")

treatments_sales = final_master.groupby("Treatment_Type")["Total_Revenue"].sum().reset_index().sort_values(by = "Total_Revenue", ascending = False)
print()
print(treatments_sales.to_string(index = False))

print("\nQ21: Revenue by year")

annual_sales = final_master.groupby(final_master.Appointment_Date.dt.year)["Total_Revenue"].sum().reset_index()
annual_sales = annual_sales.rename(columns = {"Appointment_Date": "Year"})
print()
print(annual_sales.to_string(index = False))

print("\nQ22: Revenue by month")

monthly_sales = final_master.groupby(final_master.Appointment_Date.dt.to_period("M"))["Total_Revenue"].sum().reset_index()
monthly_sales = monthly_sales.rename(columns = {"Appointment_Date": "Month"})
monthly_sales["Month"] = monthly_sales["Month"].dt.strftime("%m-%Y")
print()
print(monthly_sales.to_string(index = False))

print("\nStage 5: Data Visualisation")

print("\nQ23: Top 10 doctors by revenue (bar chart)")

import matplotlib.pyplot as plt
doctor_bar10 = final_master.groupby("Doctor_Name")["Total_Revenue"].sum().sort_values(ascending = False).head(10)
doctor_bar10.plot(kind = "bar", color = "green")
plt.title("Top 10 Doctors by Revenue")
plt.xlabel("Doctor's name")
plt.xticks(rotation = 45)
plt.ylabel("Revenue")
plt.ticklabel_format(style = "plain", axis = "y")
plt.show()

print("\nQ24: Revenue by hospital (bar chart)")

hospital_bar = final_master.groupby("Hospital_Name")["Total_Revenue"].sum()
hospital_bar = hospital_bar.iloc[hospital_bar.index.str.extract(r'(\d+)')[0].astype(int).argsort()]
hospital_bar.plot(kind = "bar", color = "mediumblue")
plt.title("Revenue by Hospitals")
plt.xlabel("Hospital's name")
plt.xticks(rotation = 45)
plt.ylabel("Revenue")
plt.ticklabel_format(style = "plain", axis = "y")
plt.show()

print("\nQ25: Monthly revenue trends (line chart)")

monthly_trend = final_master.groupby(final_master.Appointment_Date.dt.to_period("M"))["Total_Revenue"].sum()
monthly_trend.plot(kind = "line", color = "midnightblue")
plt.title("Monthly Revenue Trends")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.ticklabel_format(style = "plain", axis = "y")
plt.show()

print("\nQ26: Patient category distribution (pie chart)")

import matplotlib.cm as cm
patient_pie = final_master.groupby("Patient_Category")["Total_Revenue"].sum()
colors = cm.Set2.colors[:len(patient_pie)]
patient_pie.plot(kind = "pie", autopct = '%1.1f%%', colors = colors)
plt.title("Patient Category Distribution")
plt.show()

print("\nQ27: Treatment cost distribution (histogram)")

final_master["Treatment_Cost"].plot(kind = "hist", color = "indigo", edgecolor="white")
plt.title("Treatment Cost Distribution")
plt.xlabel("Treatment Cost")
plt.show()

print("\nQ28: Correlation heatmap")

import seaborn as sns
numeric_data = final_master.select_dtypes(include = "number")
correlation_matrix = numeric_data.corr()
sns.heatmap(correlation_matrix, annot = True, fmt = ".2f", cmap = "coolwarm", center = 0, linewidths = 0.5,
            square = True, cbar_kws = {"label":"Correlation Coefficient"})
plt.title("Correlation Heatmap of Sales Data")
plt.tight_layout()
plt.show()

print("\nAll 5 charts will be saved separately")

#Exporting final_master dataset

final_master.to_csv("healthcare_master_dataset.csv", index = False)
final_master.to_excel("healthcare_master_dataset.xlsx", index = False)
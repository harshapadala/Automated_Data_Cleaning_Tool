import streamlit as st
import pandas as pd
from io import BytesIO
from src.cleaner import DataCleaner
from src.quality import DataQualityAnalyzer

st.set_page_config(page_title="Automated Data Cleaning Tool",page_icon="🧹",layout="wide")

st.title("🧹 Automated Data Cleaning Tool")
st.write("Upload a CSV or Excel dataset and clean it automatically.")

uploaded_file=st.file_uploader("Upload your dataset",type=["csv","xlsx","xls"])

if uploaded_file is not None:
    file_name=uploaded_file.name

    try:
        if file_name.lower().endswith(".csv"):
            data=pd.read_csv(uploaded_file)
        else:
            data=pd.read_excel(uploaded_file)
    except Exception as error:
        st.error("Unable to read the uploaded file.")
        st.error(f"Error: {error}")
        st.stop()

    if data.empty:
        st.error("The uploaded dataset is empty.")
        st.stop()

    if len(data.columns)==0:
        st.error("The dataset does not contain any columns.")
        st.stop()

    if len(data)>1000000:
        st.error("Dataset is too large. Maximum supported size is 1,000,000 rows.")
        st.stop()

    st.success("Dataset uploaded successfully.")

    st.subheader("Dataset Preview")
    st.dataframe(data.head(10),use_container_width=True)

    st.subheader("Dataset Information")

    col1,col2,col3,col4=st.columns(4)

    with col1:
        st.metric("Rows",data.shape[0])

    with col2:
        st.metric("Columns",data.shape[1])

    with col3:
        st.metric("Missing Values",int(data.isna().sum().sum()))

    with col4:
        st.metric("Duplicate Rows",int(data.duplicated().sum()))

    st.divider()

    if st.button("🧹 Clean Dataset",type="primary"):

        with st.spinner("Cleaning your dataset..."):
            try:
                cleaner=DataCleaner(data)
                cleaned_data=cleaner.clean(use_ml=True)
            except Exception as error:
                st.error("An error occurred while cleaning the dataset.")
                st.error(f"Error: {error}")
                st.stop()

        quality_analyzer=DataQualityAnalyzer(data,cleaned_data,cleaner.get_log())
        quality_report=quality_analyzer.compare()

        st.success("Dataset cleaned successfully!")

        st.subheader("Cleaning Results")

        col1,col2,col3,col4=st.columns(4)

        with col1:
            st.metric("Original Rows",len(data))

        with col2:
            st.metric("Cleaned Rows",len(cleaned_data))

        with col3:
            st.metric("Original Missing",int(data.isna().sum().sum()))

        with col4:
            st.metric("Remaining Missing",int(cleaned_data.isna().sum().sum()))

        st.subheader("Data Quality")

        before_score=quality_report["before"]["quality_score"]
        after_score=quality_report["after"]["quality_score"]
        improvement=quality_report["improvement"]

        col1,col2,col3=st.columns(3)

        with col1:
            st.metric("Before Cleaning",before_score)

        with col2:
            st.metric("After Cleaning",after_score)

        with col3:
            st.metric("Improvement",improvement)

        st.subheader("Quality Dimensions")

        before_quality=quality_report["before"]
        after_quality=quality_report["after"]

        quality_table=pd.DataFrame({
            "Metric":["Completeness","Validity","Uniqueness","Consistency"],
            "Before":[
                before_quality["completeness"],
                before_quality["validity"],
                before_quality["uniqueness"],
                before_quality["consistency"]
            ],
            "After":[
                after_quality["completeness"],
                after_quality["validity"],
                after_quality["uniqueness"],
                after_quality["consistency"]
            ]
        })

        st.dataframe(quality_table,use_container_width=True,hide_index=True)

        st.subheader("Quality Comparison")

        chart_data=quality_table.set_index("Metric")[["Before","After"]]

        st.bar_chart(chart_data)

        st.subheader("Cleaned Dataset")

        st.dataframe(cleaned_data.head(10),use_container_width=True)

        st.subheader("Dataset Changes")

        col1,col2=st.columns(2)

        with col1:
            st.write("**Before Cleaning**")
            st.write(f"Rows: {data.shape[0]}")
            st.write(f"Columns: {data.shape[1]}")

        with col2:
            st.write("**After Cleaning**")
            st.write(f"Rows: {cleaned_data.shape[0]}")
            st.write(f"Columns: {cleaned_data.shape[1]}")

        st.subheader("Cleaning Operations")

        cleaning_log=cleaner.get_log()

        if cleaning_log:
            for item in cleaning_log:
                operation=item.get("operation","Unknown operation")
                details={key:value for key,value in item.items() if key!="operation"}

                st.write(f"✅ **{operation}**")

                if details:
                    st.json(details)
        else:
            st.info("No cleaning operations were recorded.")

        st.subheader("Anomaly Detection")

        anomaly_score=quality_report.get("anomaly_score",100)

        st.metric("Anomaly Safety Score",anomaly_score)

        st.subheader("Download")

        col1,col2=st.columns(2)

        csv_data=cleaned_data.to_csv(index=False)

        with col1:
            st.download_button(
                label="⬇️ Download CSV",
                data=csv_data,
                file_name="cleaned_data.csv",
                mime="text/csv"
            )

        excel_buffer=BytesIO()

        with pd.ExcelWriter(excel_buffer,engine="openpyxl") as writer:
            cleaned_data.to_excel(
                writer,
                index=False,
                sheet_name="Cleaned Data"
            )

        with col2:
            st.download_button(
                label="⬇️ Download Excel",
                data=excel_buffer.getvalue(),
                file_name="cleaned_data.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

        st.success("Your cleaned dataset is ready to download.")
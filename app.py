import streamlit as st
import pandas as pd

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Personal AI Data Analyst",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Personal AI Data Analyst")

st.write(
    "Upload any CSV, Excel, or JSON dataset and analyze it automatically."
)

# -----------------------------
# File Upload
# -----------------------------
uploaded_file = st.file_uploader(
    "📂 Upload your dataset",
    type=["csv", "xlsx", "xls", "json"]
)

if uploaded_file is not None:

    try:

        file_name = uploaded_file.name.lower()

        # -----------------------------
        # Read Dataset
        # -----------------------------
        if file_name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)

        elif file_name.endswith(".xlsx") or file_name.endswith(".xls"):
            df = pd.read_excel(uploaded_file)

        elif file_name.endswith(".json"):
            df = pd.read_json(uploaded_file)

        else:
            st.error("Unsupported file format.")
            st.stop()

        st.success("✅ File uploaded successfully!")

        # -----------------------------
        # Dataset Preview
        # -----------------------------
        st.subheader("📊 Dataset Preview")

        st.dataframe(
            df,
            use_container_width=True
        )

        # -----------------------------
        # Dataset Information
        # -----------------------------
        st.subheader("📌 Dataset Information")

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Rows", df.shape[0])

        with col2:
            st.metric("Columns", df.shape[1])

        with col3:
            st.metric(
                "Missing Values",
                int(df.isnull().sum().sum())
            )

        with col4:
            st.metric(
                "Duplicate Rows",
                int(df.duplicated().sum())
            )

        # -----------------------------
        # Column Names
        # -----------------------------
        st.subheader("📋 Column Names")

        st.write(df.columns.tolist())

        # -----------------------------
        # Data Types
        # -----------------------------
        st.subheader("🧾 Data Types")

        dtype_df = pd.DataFrame({
            "Column": df.columns,
            "Data Type": df.dtypes.astype(str).values
        })

        st.dataframe(
            dtype_df,
            use_container_width=True
        )

        # -----------------------------
        # Statistical Summary
        # -----------------------------
        st.subheader("📊 Statistical Summary")

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        if numeric_columns:

            st.dataframe(
                df[numeric_columns].describe(),
                use_container_width=True
            )

        else:

            st.info(
                "No numeric columns found in this dataset."
            )

        # -----------------------------
        # Missing Values
        # -----------------------------
        st.subheader("🔍 Missing Values")

        missing_values = df.isnull().sum()

        missing_df = pd.DataFrame({
            "Column": missing_values.index,
            "Missing Values": missing_values.values
        })

        st.dataframe(
            missing_df,
            use_container_width=True
        )

        # -----------------------------
        # Duplicate Rows
        # -----------------------------
        st.subheader("🔄 Duplicate Rows")

        duplicate_count = df.duplicated().sum()

        st.write(
            f"Number of duplicate rows: **{duplicate_count}**"
        )

        # -----------------------------
        # Automatic Visualization
        # -----------------------------
        st.subheader("📈 Automatic Visualization")

        if numeric_columns:

            selected_column = st.selectbox(
                "Select a numeric column",
                numeric_columns
            )

            st.bar_chart(
                df[selected_column]
            )

        else:

            st.info(
                "Visualization is available when numeric columns exist."
            )

        # -----------------------------
        # Categorical Visualization
        # -----------------------------
        categorical_columns = df.select_dtypes(
            exclude="number"
        ).columns.tolist()

        if categorical_columns:

            st.subheader("📊 Categorical Analysis")

            selected_category = st.selectbox(
                "Select a categorical column",
                categorical_columns
            )

            value_counts = (
                df[selected_category]
                .value_counts()
                .head(20)
            )

            st.bar_chart(value_counts)

        # -----------------------------
        # Ask Your Data
        # -----------------------------
        st.subheader("💬 Ask Your Data")

        question = st.text_input(
            "Ask a question about your dataset",
            placeholder="Example: What is the average age?"
        )

        if question:

            question_lower = question.lower()

            # --------------------------------
            # Number of rows
            # --------------------------------
            if (
                "how many rows" in question_lower
                or "number of rows" in question_lower
                or "total rows" in question_lower
                or "how many records" in question_lower
            ):

                st.success(
                    f"This dataset contains **{len(df)} rows**."
                )

            # --------------------------------
            # Number of columns
            # --------------------------------
            elif (
                "how many columns" in question_lower
                or "number of columns" in question_lower
            ):

                st.success(
                    f"This dataset contains **{len(df.columns)} columns**."
                )

            # --------------------------------
            # Column names
            # --------------------------------
            elif (
                "column names" in question_lower
                or "columns" in question_lower
            ):

                st.write(
                    "The columns in this dataset are:"
                )

                st.write(
                    df.columns.tolist()
                )

            # --------------------------------
            # Missing values
            # --------------------------------
            elif (
                "missing values" in question_lower
                or "null values" in question_lower
                or "empty values" in question_lower
            ):

                st.dataframe(
                    missing_df,
                    use_container_width=True
                )

            # --------------------------------
            # Duplicate rows
            # --------------------------------
            elif (
                "duplicate" in question_lower
                or "duplicates" in question_lower
            ):

                st.write(
                    f"There are **{duplicate_count} duplicate rows**."
                )

            # --------------------------------
            # Find a column mentioned
            # --------------------------------
            else:

                matched_column = None

                for column in df.columns:

                    if str(column).lower() in question_lower:

                        matched_column = column
                        break

                # --------------------------------
                # Numeric column questions
                # --------------------------------
                if (
                    matched_column is not None
                    and matched_column in numeric_columns
                ):

                    series = df[matched_column].dropna()

                    # Highest
                    if (
                        "highest" in question_lower
                        or "maximum" in question_lower
                        or "max" in question_lower
                        or "largest" in question_lower
                    ):

                        st.success(
                            f"The highest value in "
                            f"**{matched_column}** is "
                            f"**{series.max()}**."
                        )

                    # Lowest
                    elif (
                        "lowest" in question_lower
                        or "minimum" in question_lower
                        or "min" in question_lower
                        or "smallest" in question_lower
                    ):

                        st.success(
                            f"The lowest value in "
                            f"**{matched_column}** is "
                            f"**{series.min()}**."
                        )

                    # Average
                    elif (
                        "average" in question_lower
                        or "mean" in question_lower
                    ):

                        st.success(
                            f"The average of "
                            f"**{matched_column}** is "
                            f"**{series.mean():.2f}**."
                        )

                    # Total
                    elif (
                        "total" in question_lower
                        or "sum" in question_lower
                    ):

                        st.success(
                            f"The total of "
                            f"**{matched_column}** is "
                            f"**{series.sum():.2f}**."
                        )

                    # Median
                    elif "median" in question_lower:

                        st.success(
                            f"The median of "
                            f"**{matched_column}** is "
                            f"**{series.median():.2f}**."
                        )

                    # Standard deviation
                    elif (
                        "standard deviation" in question_lower
                        or "std" in question_lower
                    ):

                        st.success(
                            f"The standard deviation of "
                            f"**{matched_column}** is "
                            f"**{series.std():.2f}**."
                        )

                    # Count
                    elif (
                        "count" in question_lower
                        or "number of" in question_lower
                    ):

                        st.success(
                            f"The number of valid values in "
                            f"**{matched_column}** is "
                            f"**{series.count()}**."
                        )

                    else:

                        st.info(
                            f"**{matched_column}** is a numeric column. "
                            f"You can ask about its average, total, "
                            f"highest, lowest, median or standard deviation."
                        )

                # --------------------------------
                # Categorical column questions
                # --------------------------------
                elif matched_column is not None:

                    series = df[matched_column].dropna()

                    if (
                        "unique" in question_lower
                        or "different" in question_lower
                    ):

                        st.success(
                            f"**{matched_column}** has "
                            f"**{series.nunique()} unique values**."
                        )

                    elif (
                        "most common" in question_lower
                        or "frequent" in question_lower
                        or "popular" in question_lower
                    ):

                        most_common = series.value_counts().idxmax()

                        count = series.value_counts().max()

                        st.success(
                            f"The most common value in "
                            f"**{matched_column}** is "
                            f"**{most_common}**, appearing "
                            f"**{count} times**."
                        )

                    else:

                        st.info(
                            f"**{matched_column}** is a categorical column. "
                            f"You can ask about its unique values or "
                            f"most common value."
                        )

                # --------------------------------
                # No column matched
                # --------------------------------
                else:

                    st.warning(
                        "I couldn't identify the column from your question. "
                        "Please mention a column name from your dataset."
                    )

        # -----------------------------
        # Download Processed Dataset
        # -----------------------------
        st.subheader("⬇️ Download Dataset")

        csv_data = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download CSV",
            data=csv_data,
            file_name="analyzed_dataset.csv",
            mime="text/csv"
        )

    except Exception as e:

        st.error(
            f"❌ Error while reading the dataset: {e}"
        )
import altair as alt
import pandas as pd
import streamlit as st

species_colors = {"Adelie": "#3B3B6D", "Chinstrap": "#4B788C", "Gentoo": "#61A9A6"}


def main():
    st.header("Visual Interaction", divider="blue")
    st.write(
        """
    This is the interactive visualization section! Here, you can upload your own Penguin CSV file 
    and customize the scatter plots to explore the data in various ways. 
    Feel free to choose different variables and visualize the relationships between them.
    You can find the dataset [here](https://github.com/allisonhorst/palmerpenguins).
    """
    )

    uploaded_file = st.file_uploader("Upload your Penguin CSV file", type="csv")
    if uploaded_file is not None:
        try:
            df = pd.read_csv(uploaded_file)
            required_columns = [
                "species",
                "island",
                "bill_length_mm",
                "bill_depth_mm",
                "flipper_length_mm",
                "body_mass_g",
                "sex",
            ]
            if all(column in df.columns for column in required_columns):
                df.rename(
                    columns={
                        "bill_length_mm": "bill length (mm)",
                        "bill_depth_mm": "bill depth (mm)",
                        "flipper_length_mm": "flipper length (mm)",
                        "body_mass_g": "body mass (g)",
                    },
                    inplace=True,
                )
                st.subheader("Uploaded Data")
                st.write(df)

                st.subheader("Interactive Scatter Plot with Altair")
                numeric_columns = [
                    "bill length (mm)",
                    "bill depth (mm)",
                    "flipper length (mm)",
                    "body mass (g)",
                ]
                x_axis = st.selectbox(
                    "Choose X axis",
                    options=numeric_columns,
                    index=numeric_columns.index("flipper length (mm)"),
                )
                y_axis = st.selectbox(
                    "Choose Y axis",
                    options=numeric_columns,
                    index=numeric_columns.index("body mass (g)"),
                )
                color_var = st.selectbox(
                    "Choose Color Variable",
                    options=["species", "sex"],
                    index=0,
                )

                color_scale = alt.Scale(
                    domain=list(species_colors.keys()), range=list(species_colors.values())
                )

                scatter_chart = (
                    alt.Chart(df)
                    .mark_circle(size=60)
                    .encode(
                        x=x_axis,
                        y=y_axis,
                        color=alt.Color(color_var, scale=color_scale)
                        if color_var == "species"
                        else color_var,
                        tooltip=list(df.columns),
                    )
                    .interactive()
                )

                st.altair_chart(scatter_chart, width="stretch")
            else:
                st.error(
                    "Sorry, but this seems to be the wrong CSV file. Please check if you uploaded the Palmer Penguins data."
                )
        except Exception as e:
            st.error(
                f"An error occurred while processing the file: {e}. Please ensure you upload a valid CSV file."
            )


if __name__ == "__main__":
    main()

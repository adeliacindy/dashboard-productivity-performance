import streamlit as st
from components.data_display import display_data
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def dashboard():
    st.title("Dashboard Productivity Performance")
    st.write(f"Welcome {st.session_state['username']}!")

    # Restrict data visibility to 'divhead' users only
    if st.session_state["username"] == "divhead":
        main_tabs = st.tabs(["Dashboard", "Raw Data"])

        with main_tabs[0]:
            dashboard_tabs = st.tabs(["Performance Dashboard (Recovery)", "Incentive Dashboard (Recovery)"])

            with dashboard_tabs[0]:
                st.write("### Performance Dashboard (Recovery)")
                file_path = "src/excel_template/excel_template.xlsx"
                sheet_data = pd.read_excel(file_path, sheet_name="Data Incentive (R)")

                # Calculate metrics
                total_staff = len(sheet_data)
                target_sum = sheet_data["Target"].sum()
                incentives_estimation = sheet_data["Insentif"].sum()
                amount_collected = sheet_data["Amount Collected"].sum()
                avg_performance = sheet_data["Performance"].mean()

                # Display metrics and donut chart side by side
                st.markdown("""
                <style>
                .container {
                    display: flex;
                    justify-content: space-between;
                    align-items: flex-start;
                }
                .cards {
                    flex: 2;
                }
                .chart {
                    flex: 1;
                    margin-left: 20px;
                }
                .card-row {
                    display: flex;
                    justify-content: space-between;
                    margin-bottom: 20px;
                }
                .card {
                    border: 2px solid #ccc;
                    border-radius: 10px;
                    padding: 20px;
                    flex: 1;
                    margin: 0 10px;
                    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                    background: none;
                }
                .card h3 {
                    margin: 0;
                    font-size: 1.5em;
                }
                .card p {
                    margin: 5px 0 0;
                    font-size: 1.2em;
                }
                </style>
                """, unsafe_allow_html=True)

                st.markdown(f"""
                <div class="container">
                    <div class="cards">
                        <div class="card-row">
                            <div class="card">
                                <h3>Total Staff</h3>
                                <p>{total_staff}</p>
                            </div>
                            <div class="card">
                                <h3>Target</h3>
                                <p>{target_sum:,}</p>
                            </div>
                        </div>
                        <div class="card-row">
                            <div class="card">
                                <h3>Incentives Estimation</h3>
                                <p>{incentives_estimation:,}</p>
                            </div>
                            <div class="card">
                                <h3>Amount Collected</h3>
                                <p>{amount_collected:,}</p>
                            </div>
                        </div>
                    </div>
                    <div class="chart">
                        """, unsafe_allow_html=True)

                fig = px.pie(
                    names=["% Performance"],
                    values=[avg_performance],
                    hole=0.5,
                    title="% Performance"
                )
                st.plotly_chart(fig)

                # Bar chart and overlapping line chart
                fig = go.Figure()

                # Bar chart for sum of target by Div Head
                div_heads = sheet_data["Div Head"].unique()
                target_sums = [sheet_data[sheet_data["Div Head"] == div_head]["Target"].sum() for div_head in div_heads]
                fig.add_trace(go.Bar(
                    x=div_heads,
                    y=target_sums,
                    name="Sum of Target",
                    marker=dict(color="blue")
                ))

                # Line chart for sum of amount collected by Div Head
                amount_collected_sums = [sheet_data[sheet_data["Div Head"] == div_head]["Amount Collected"].sum() for div_head in div_heads]
                fig.add_trace(go.Scatter(
                    x=div_heads,
                    y=amount_collected_sums,
                    name="Sum of Amount Collected",
                    mode="lines+markers",
                    line=dict(color="red", width=2),
                    fillcolor="rgba(255, 0, 0, 0.2)"
                ))

                fig.update_layout(
                    title="Performance by Div Head",
                    xaxis_title="Div Head",
                    yaxis_title="Values",
                    template="plotly_dark",
                    barmode="overlay"
                )

                st.plotly_chart(fig)

                st.markdown("""
                    </div>
                </div>
                """, unsafe_allow_html=True)

            with dashboard_tabs[1]:
                st.write("### Incentive Dashboard (Recovery)")
                st.write("Placeholder for Incentive Dashboard")

        with main_tabs[1]:
            st.write("### Raw Data")
            display_data()
    else:
        st.error("You do not have permission to view this data.")
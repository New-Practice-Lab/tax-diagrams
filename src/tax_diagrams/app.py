import streamlit as st
import plotly.graph_objects as go


def create_sankey_diagram():
    """Create a Sankey diagram for WA Working Families Tax Credit applications."""

    # Define the nodes
    # Node 0: All Applicants
    # Node 1: MEF
    # Node 2: dor.wa.gov
    # Node 3: Paper

    labels = [
        "All Applicants",
        "MEF",
        "dor.wa.gov",
        "Paper"
    ]

    # Define colors for each node
    colors = [
        "#1f77b4",  # All Applicants - blue
        "#2ca02c",  # MEF - green
        "#ff7f0e",  # dor.wa.gov - orange
        "#d62728"   # Paper - red
    ]

    # Define the flows (source, target, value)
    # Total = 100 applicants (for easy percentage calculation)
    source = [0, 0, 0]      # All from "All Applicants"
    target = [1, 2, 3]      # To MEF, dor.wa.gov, Paper
    value = [81, 15, 4]     # 81%, 15%, 4%

    # Create the Sankey diagram
    fig = go.Figure(data=[go.Sankey(
        node=dict(
            pad=15,
            thickness=20,
            line=dict(color="black", width=0.5),
            label=labels,
            color=colors
        ),
        link=dict(
            source=source,
            target=target,
            value=value,
            color=[
                "rgba(44, 160, 44, 0.4)",   # MEF - green with transparency
                "rgba(255, 127, 14, 0.4)",  # dor.wa.gov - orange with transparency
                "rgba(214, 39, 40, 0.4)"    # Paper - red with transparency
            ]
        )
    )])

    fig.update_layout(
        title="WA Working Families Tax Credit Application Channels",
        font=dict(size=12),
        height=500
    )

    return fig


def main():
    st.set_page_config(
        page_title="WA Tax Credit Applications",
        page_icon="📊",
        layout="wide"
    )

    st.title("WA Working Families Tax Credit")
    st.subheader("Application Channel Distribution")

    # Display the Sankey diagram
    fig = create_sankey_diagram()
    st.plotly_chart(fig, use_container_width=True)

    # Display summary statistics
    st.markdown("---")
    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("MEF (Electronic Filing)", "81%")

    with col2:
        st.metric("dor.wa.gov (Online Portal)", "15%")

    with col3:
        st.metric("Paper Applications", "4%")


if __name__ == "__main__":
    main()


import streamlit as st
import json
from auditor import audit_config

st.set_page_config(
    page_title="Network Security Auditor",
    page_icon="🛡️",
    layout="wide"
)

st.title("Network Configuration Security Auditor")
st.caption("CS 158B | Group 6")

st.write(
    "Evaluate network configurations against "
    "predefined cybersecurity policies."
)

uploaded_file = st.file_uploader(
    "Upload Network Configuration",
    type=["json"]
)

if uploaded_file is not None:

    try:
        config = json.load(uploaded_file)
    except (ValueError, UnicodeError):
        st.error("Invalid JSON configuration file.")
        st.stop()

    if not isinstance(config, dict):
        st.error("Configuration must be a JSON object.")
        st.stop()

    results = audit_config(config)

    total = len(results)
    passed = sum(result["passed"] for result in results)
    failed = total - passed
    score = passed / total * 100

    st.divider()

    st.subheader(
        f"Device: {config.get('hostname', 'Unknown')}"
    )

    with st.container(border=True):

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Compliance Score", f"{score:.0f}%")
        col2.metric("Total Rules", total)
        col3.metric("Passed", passed)
        col4.metric("Failed", failed)

        st.progress(score / 100)

        if failed == 0:
            st.success("Configuration is compliant.")
        else:
            st.error(
                f"Noncompliant: {failed} security violations detected."
            )

        st.divider()

        st.subheader("Security Audit Results")

        for result in results:

            if result["passed"]:
                status = ":green[PASS]"
                icon = ":material/check_circle:"
            else:
                status = ":red[FAIL]"
                icon = ":material/cancel:"

            with st.expander(
                f"{result['name']} — {status}",
                expanded=False,
                icon=icon
            ):

                col1, col2, col3 = st.columns(3)

                col1.markdown("**Expected**")
                col1.write(result["expected"])

                col2.markdown("**Actual**")
                col2.write(result["actual"])

                col3.markdown("**Severity**")
                col3.write(result["severity"])

                if result["passed"]:
                    st.success(
                        "This setting satisfies the security policy."
                    )
                else:
                    st.markdown("**Recommended Correction**")
                    st.warning(result["recommendation"])

    st.caption(
        "Compliance reflects only the implemented rules "
        "and does not guarantee network security."
    )

    st.divider()

    st.download_button(
        label="Download Audit Report",
        data=json.dumps(results, indent=4),
        file_name="audit_report.json",
        mime="application/json",
        icon=":material/download:"
    )

    with st.expander("View Original Configuration"):
        st.json(config)

else:
    st.info("Upload a synthetic JSON configuration to begin.")
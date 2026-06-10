import streamlit as st

st.set_page_config(
    page_title="Aerospace Shadow Certifier",
    page_icon="✈️",
    layout="wide"
)

st.title("✈️ Aerospace Shadow Certifier")
st.caption(
    "Expert simulator for parallel certification strategies covering novel materials, "
    "3D-printed parts, drone/UAV components, and aerospace hardware."
)

part_description = st.text_area(
    "Part Description",
    height=180,
    placeholder="Example: Carbon-fiber reinforced 3D-printed UAV motor mount for a VTOL drone."
)


def assess_part(description: str):
    text = description.lower()

    additive = any(
        word in text for word in
        ["3d print", "3d-printed", "additive", "printed", "am"]
    )

    composite = any(
        word in text for word in
        ["carbon", "composite", "fiber", "fiberglass", "cfrp"]
    )

    metallic = any(
        word in text for word in
        ["titanium", "aluminum", "steel", "metal", "inconel"]
    )

    flight_critical = any(
        word in text for word in
        ["motor mount", "wing", "propeller", "flight control",
         "structural", "load bearing", "landing gear"]
    )

    drone = any(
        word in text for word in
        ["uav", "drone", "vtol", "multirotor"]
    )

    # Material Certification Strategy
    strategy = []

    strategy.append(
        "- Establish material pedigree and traceability from raw material supplier to final part."
    )

    if additive:
        strategy.append(
            "- Qualify additive manufacturing process, machine configuration, build orientation, and post-processing route."
        )
        strategy.append(
            "- Create a frozen manufacturing baseline before certification testing."
        )

    if composite:
        strategy.append(
            "- Generate material allowables using coupon-level testing and environmental conditioning."
        )

    if metallic:
        strategy.append(
            "- Verify chemistry, heat treatment, corrosion resistance, and fatigue properties."
        )

    if drone:
        strategy.append(
            "- Align evidence package with UAV airworthiness expectations and operational risk category."
        )

    # Test Protocol
    protocol = [
        "1. Material characterization (tensile, compression, shear, density).",
        "2. Environmental exposure (temperature, humidity, UV, fluids).",
        "3. Fatigue and durability testing.",
        "4. Vibration and shock testing.",
        "5. Static ultimate-load testing.",
        "6. Manufacturing repeatability study.",
        "7. Non-destructive inspection validation.",
        "8. Final system integration and flight-representative testing."
    ]

    if additive:
        protocol.insert(
            1,
            "1A. Build-to-build variability assessment for additive manufacturing."
        )

    # Risk Estimation
    risk_score = 25

    if additive:
        risk_score += 20

    if composite:
        risk_score += 15

    if flight_critical:
        risk_score += 20

    if drone:
        risk_score += 10

    risk_score = min(risk_score, 95)

    if risk_score < 35:
        risk_label = "LOW"
    elif risk_score < 65:
        risk_label = "MEDIUM"
    else:
        risk_label = "HIGH"

    # Documentation
    docs = [
        "- Material specification and supplier certificates",
        "- Manufacturing process specification",
        "- Inspection and quality-control plan",
        "- Test plan and acceptance criteria",
        "- Test reports and raw data package",
        "- Configuration management records",
        "- Risk assessment and mitigation log",
        "- Compliance matrix mapping requirements to evidence",
        "- Change-control history",
        "- Final certification evidence dossier"
    ]

    return strategy, protocol, risk_label, risk_score, docs


if st.button("Generate Certification Strategy", type="primary"):
    if not part_description.strip():
        st.warning("Please enter a part description.")
    else:
        strategy, protocol, risk_label, risk_score, docs = assess_part(
            part_description
        )

        st.subheader("📋 Material Certification Strategy")
        st.markdown("\n".join(strategy))

        st.subheader("🧪 Test Protocol Outline")
        st.markdown("\n".join(protocol))

        st.subheader("⚠️ Risk of Rejection")
        st.metric(
            label="Estimated Risk",
            value=f"{risk_label} ({risk_score}%)"
        )

        st.subheader("📁 Documentation Template Pointers")
        st.markdown("\n".join(docs))

        st.subheader("📝 Certification Dialogue Simulation")

        certifier_comment = f"""
**Certification Authority:**

Your submission appears to involve:
{part_description}

Before approval consideration, provide:
1. Traceability evidence.
2. Structural test data.
3. Environmental qualification results.
4. Manufacturing repeatability evidence.
5. Inspection acceptance criteria.
"""

        applicant_response = """
**Recommended Applicant Response:**

- Provide complete material pedigree.
- Demonstrate repeatable manufacturing controls.
- Submit coupon, subcomponent, and full-scale test results.
- Show margin-of-safety calculations.
- Include anomaly tracking and corrective actions.
"""

        st.markdown(certifier_comment)
        st.markdown(applicant_response)

st.divider()
st.caption("Educational planning tool. Not a substitute for formal aerospace certification review.")
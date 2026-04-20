import streamlit as st
import pickle
import pandas as pd
import numpy as np
from pathlib import Path

# Page configuration
st.set_page_config(
    page_title="PPI Risk Assessment",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS styling
st.markdown("""
<style>
    .main {
        padding: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1.5rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }
    .risk-high {
        color: #d73726;
        font-weight: bold;
    }
    .risk-low {
        color: #0cce6b;
        font-weight: bold;
    }
    .info-box {
        background-color: #e3f2fd;
        padding: 1rem;
        border-left: 4px solid #1976d2;
        border-radius: 0.25rem;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Title
st.title("🏥 PPI Risk Assessment for Older Hip Fracture Patients")
st.markdown("---")

# Load model
@st.cache_resource
def load_model():
    with open('XGB.pkl', 'rb') as f:
        return pickle.load(f)

try:
    model = load_model()
    
    # Sidebar - Input method selection
    st.sidebar.header("📊 Input Method")
    input_method = st.sidebar.radio(
        "Select input method:",
        ["Single Patient Assessment", "Batch CSV Upload"],
        label_visibility="collapsed"
    )
    
    if input_method == "Single Patient Assessment":
        st.sidebar.header("🔬 Laboratory Test Parameters")
        
        # Create two-column layout to optimize space
        col1, col2 = st.columns(2)
        
        input_values = {}
        
        # Hematology parameters
        with col1:
            st.subheader("Hematology Indices")
            input_values['WBC'] = st.number_input("WBC (10³/µL)", value=7.0, min_value=0.0, format="%.2f")
            input_values['RBC'] = st.number_input("RBC (10⁶/µL)", value=4.5, min_value=0.0, format="%.2f")
            input_values['HGB'] = st.number_input("HGB (g/dL)", value=13.0, min_value=0.0, format="%.2f")
            input_values['HCT'] = st.number_input("HCT (%)", value=39.0, min_value=0.0, format="%.2f")
            input_values['MCV'] = st.number_input("MCV (fL)", value=87.0, min_value=0.0, format="%.2f")
            input_values['MCH'] = st.number_input("MCH (pg)", value=29.0, min_value=0.0, format="%.2f")
            input_values['MCHC'] = st.number_input("MCHC (g/dL)", value=33.0, min_value=0.0, format="%.2f")
            input_values['PLT'] = st.number_input("PLT (10³/µL)", value=250.0, min_value=0.0, format="%.2f")
        
        with col2:
            st.subheader("Differential Count")
            input_values['LYMPH%'] = st.number_input("LYMPH%", value=25.0, min_value=0.0, max_value=100.0, format="%.2f")
            input_values['MONO%'] = st.number_input("MONO%", value=7.0, min_value=0.0, max_value=100.0, format="%.2f")
            input_values['NEUT%'] = st.number_input("NEUT%", value=65.0, min_value=0.0, max_value=100.0, format="%.2f")
            input_values['EO%'] = st.number_input("EO%", value=2.0, min_value=0.0, max_value=100.0, format="%.2f")
            input_values['BASO%'] = st.number_input("BASO%", value=1.0, min_value=0.0, max_value=100.0, format="%.2f")
            input_values['RDW-CV'] = st.number_input("RDW-CV (%)", value=12.5, min_value=0.0, format="%.2f")
            input_values['PDW'] = st.number_input("PDW (fL)", value=15.0, min_value=0.0, format="%.2f")
            input_values['MPV'] = st.number_input("MPV (fL)", value=9.5, min_value=0.0, format="%.2f")
        
        # Absolute cell counts and other indices
        col3, col4 = st.columns(2)
        
        with col3:
            st.subheader("Absolute Cell Count")
            input_values['LYMPH#'] = st.number_input("LYMPH# (10³/µL)", value=1.8, min_value=0.0, format="%.2f")
            input_values['MONO#'] = st.number_input("MONO# (10³/µL)", value=0.5, min_value=0.0, format="%.2f")
            input_values['NEUT#'] = st.number_input("NEUT# (10³/µL)", value=4.5, min_value=0.0, format="%.2f")
            input_values['EO#'] = st.number_input("EO# (10³/µL)", value=0.15, min_value=0.0, format="%.2f")
        
        with col4:
            st.subheader("Other Indices")
            input_values['BASO#'] = st.number_input("BASO# (10³/µL)", value=0.05, min_value=0.0, format="%.2f")
            input_values['PCT'] = st.number_input("PCT (%)", value=0.24, min_value=0.0, format="%.2f")
            input_values['P-LCR'] = st.number_input("P-LCR (%)", value=27.0, min_value=0.0, format="%.2f")
            input_values['CRP'] = st.number_input("CRP (mg/L)", value=3.0, min_value=0.0, format="%.2f")
        
        # Assessment button
        st.markdown("---")
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            if st.button("🔍 Risk Assessment", use_container_width=True):
                # Prepare feature data
                feature_order = ['WBC', 'RBC', 'HGB', 'HCT', 'MCV', 'MCH', 'MCHC', 'PLT',
                                'LYMPH%', 'MONO%', 'NEUT%', 'EO%', 'BASO%',
                                'LYMPH#', 'MONO#', 'NEUT#', 'EO#', 'BASO#',
                                'RDW-CV', 'PDW', 'MPV', 'PCT', 'P-LCR', 'CRP']
                
                X = pd.DataFrame([input_values])[feature_order]
                
                # Predict
                prediction = model.predict(X)[0]
                probability = model.predict_proba(X)[0]
                
                # Display results
                st.markdown("---")
                st.subheader("📋 Assessment Results")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    if prediction == 1:
                        st.markdown(f"""
                        <div class="info-box">
                        <h3>⚠️ High Risk</h3>
                        <p>This patient is assessed as <span class="risk-high">HIGH PPI RISK</span></p>
                        <p>Risk Probability: <span class="risk-high">{probability[1]*100:.1f}%</span></p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="info-box">
                        <h3>✅ Low Risk</h3>
                        <p>This patient is assessed as <span class="risk-low">LOW PPI RISK</span></p>
                        <p>Safety Probability: <span class="risk-low">{probability[0]*100:.1f}%</span></p>
                        </div>
                        """, unsafe_allow_html=True)
                
                with col2:
                    # Display probability
                    chart_data = pd.DataFrame({
                        'Category': ['Low Risk', 'High Risk'],
                        'Probability': [probability[0]*100, probability[1]*100]
                    })
                    st.bar_chart(chart_data.set_index('Category'), use_container_width=True)
                
                # Clinical recommendations
                st.markdown("---")
                st.subheader("💡 Clinical Recommendations")
                if prediction == 1:
                    st.warning("""
                    • Enhanced monitoring and follow-up recommended
                    • Consider preventive measures
                    • Regular patient status evaluation
                    • Comprehensive communication with clinicians
                    """)
                else:
                    st.success("""
                    • Continue routine clinical management
                    • Regular assessment
                    • Monitor for any adverse reactions
                    """)
    
    else:  # Batch CSV upload
        st.subheader("📤 Batch Upload CSV File")
        
        uploaded_file = st.file_uploader("Select CSV file", type=['csv'])
        
        if uploaded_file is not None:
            try:
                df = pd.read_csv(uploaded_file)
                
                # Check required columns
                feature_order = ['WBC', 'RBC', 'HGB', 'HCT', 'MCV', 'MCH', 'MCHC', 'PLT',
                                'LYMPH%', 'MONO%', 'NEUT%', 'EO%', 'BASO%',
                                'LYMPH#', 'MONO#', 'NEUT#', 'EO#', 'BASO#',
                                'RDW-CV', 'PDW', 'MPV', 'PCT', 'P-LCR', 'CRP']
                
                missing_cols = [col for col in feature_order if col not in df.columns]
                
                if missing_cols:
                    st.error(f"❌ CSV is missing the following columns: {', '.join(missing_cols)}")
                else:
                    if st.button("🚀 Start Batch Assessment", use_container_width=True):
                        X = df[feature_order]
                        
                        # Predict
                        predictions = model.predict(X)
                        probabilities = model.predict_proba(X)
                        
                        # Create results DataFrame
                        results_df = df.copy()
                        results_df['Risk Level'] = predictions.map({0: 'Low Risk', 1: 'High Risk'})
                        results_df['Low Risk Probability (%)'] = (probabilities[:, 0] * 100).round(2)
                        results_df['High Risk Probability (%)'] = (probabilities[:, 1] * 100).round(2)
                        
                        # Display results
                        st.subheader("✅ Assessment Complete")
                        st.dataframe(results_df[['Risk Level', 'Low Risk Probability (%)', 'High Risk Probability (%)']], use_container_width=True)
                        
                        # Statistics
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("Total Patients", len(results_df))
                        with col2:
                            high_risk = (predictions == 1).sum()
                            st.metric("High Risk Patients", high_risk)
                        with col3:
                            low_risk = (predictions == 0).sum()
                            st.metric("Low Risk Patients", low_risk)
                        
                        # Download results
                        csv = results_df.to_csv(index=False)
                        st.download_button(
                            label="📥 Download Results (CSV)",
                            data=csv,
                            file_name="ppi_assessment_results.csv",
                            mime="text/csv"
                        )
            
            except Exception as e:
                st.error(f"❌ File processing error: {str(e)}")

except Exception as e:
    st.error(f"❌ Model loading error: {str(e)}")
    st.info("Make sure XGB.pkl file is in the application directory")

# Footer information
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.9em'>
    <p>🔬 PPI Risk Assessment Tool v1.0</p>
    <p>This tool is for clinical reference only and cannot replace professional medical advice</p>
</div>
""", unsafe_allow_html=True)

import streamlit as st
import pickle
import pandas as pd
import numpy as np
from pathlib import Path

# 页面配置
st.set_page_config(
    page_title="PPI Risk Assessment",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# 自定义CSS样式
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

# 标题
st.title("🏥 PPI Risk Assessment for Older Hip Fracture Patients")
st.markdown("---")

# 加载模型
@st.cache_resource
def load_model():
    with open('XGB.pkl', 'rb') as f:
        return pickle.load(f)

try:
    model = load_model()
    
    # 侧边栏 - 输入方式选择
    st.sidebar.header("📊 输入方式")
    input_method = st.sidebar.radio(
        "选择输入方式:",
        ["单患者评估", "批量上传CSV"],
        label_visibility="collapsed"
    )
    
    if input_method == "单患者评估":
        st.sidebar.header("🔬 实验室检查参数")
        
        # 创建两列布局以优化空间
        col1, col2 = st.columns(2)
        
        input_values = {}
        
        # 血液学参数
        with col1:
            st.subheader("血液学指标")
            input_values['WBC'] = st.number_input("WBC (10³/µL)", value=7.0, min_value=0.0, format="%.2f")
            input_values['RBC'] = st.number_input("RBC (10⁶/µL)", value=4.5, min_value=0.0, format="%.2f")
            input_values['HGB'] = st.number_input("HGB (g/dL)", value=13.0, min_value=0.0, format="%.2f")
            input_values['HCT'] = st.number_input("HCT (%)", value=39.0, min_value=0.0, format="%.2f")
            input_values['MCV'] = st.number_input("MCV (fL)", value=87.0, min_value=0.0, format="%.2f")
            input_values['MCH'] = st.number_input("MCH (pg)", value=29.0, min_value=0.0, format="%.2f")
            input_values['MCHC'] = st.number_input("MCHC (g/dL)", value=33.0, min_value=0.0, format="%.2f")
            input_values['PLT'] = st.number_input("PLT (10³/µL)", value=250.0, min_value=0.0, format="%.2f")
        
        with col2:
            st.subheader("细胞分类")
            input_values['LYMPH%'] = st.number_input("LYMPH%", value=25.0, min_value=0.0, max_value=100.0, format="%.2f")
            input_values['MONO%'] = st.number_input("MONO%", value=7.0, min_value=0.0, max_value=100.0, format="%.2f")
            input_values['NEUT%'] = st.number_input("NEUT%", value=65.0, min_value=0.0, max_value=100.0, format="%.2f")
            input_values['EO%'] = st.number_input("EO%", value=2.0, min_value=0.0, max_value=100.0, format="%.2f")
            input_values['BASO%'] = st.number_input("BASO%", value=1.0, min_value=0.0, max_value=100.0, format="%.2f")
            input_values['RDW-CV'] = st.number_input("RDW-CV (%)", value=12.5, min_value=0.0, format="%.2f")
            input_values['PDW'] = st.number_input("PDW (fL)", value=15.0, min_value=0.0, format="%.2f")
            input_values['MPV'] = st.number_input("MPV (fL)", value=9.5, min_value=0.0, format="%.2f")
        
        # 绝对值和其他指标
        col3, col4 = st.columns(2)
        
        with col3:
            st.subheader("绝对细胞计数")
            input_values['LYMPH#'] = st.number_input("LYMPH# (10³/µL)", value=1.8, min_value=0.0, format="%.2f")
            input_values['MONO#'] = st.number_input("MONO# (10³/µL)", value=0.5, min_value=0.0, format="%.2f")
            input_values['NEUT#'] = st.number_input("NEUT# (10³/µL)", value=4.5, min_value=0.0, format="%.2f")
            input_values['EO#'] = st.number_input("EO# (10³/µL)", value=0.15, min_value=0.0, format="%.2f")
        
        with col4:
            st.subheader("其他指标")
            input_values['BASO#'] = st.number_input("BASO# (10³/µL)", value=0.05, min_value=0.0, format="%.2f")
            input_values['PCT'] = st.number_input("PCT (%)", value=0.24, min_value=0.0, format="%.2f")
            input_values['P-LCR'] = st.number_input("P-LCR (%)", value=27.0, min_value=0.0, format="%.2f")
            input_values['CRP'] = st.number_input("CRP (mg/L)", value=3.0, min_value=0.0, format="%.2f")
        
        # 评估按钮
        st.markdown("---")
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            if st.button("🔍 进行风险评估", use_container_width=True):
                # 准备特征数据
                feature_order = ['WBC', 'RBC', 'HGB', 'HCT', 'MCV', 'MCH', 'MCHC', 'PLT',
                                'LYMPH%', 'MONO%', 'NEUT%', 'EO%', 'BASO%',
                                'LYMPH#', 'MONO#', 'NEUT#', 'EO#', 'BASO#',
                                'RDW-CV', 'PDW', 'MPV', 'PCT', 'P-LCR', 'CRP']
                
                X = pd.DataFrame([input_values])[feature_order]
                
                # 预测
                prediction = model.predict(X)[0]
                probability = model.predict_proba(X)[0]
                
                # 显示结果
                st.markdown("---")
                st.subheader("📋 评估结果")
                
                col1, col2 = st.columns(2)
                
                with col1:
                    if prediction == 1:
                        st.markdown(f"""
                        <div class="info-box">
                        <h3>⚠️ 高风险</h3>
                        <p>该患者被评估为<span class="risk-high">高PPI风险</span></p>
                        <p>风险概率: <span class="risk-high">{probability[1]*100:.1f}%</span></p>
                        </div>
                        """, unsafe_allow_html=True)
                    else:
                        st.markdown(f"""
                        <div class="info-box">
                        <h3>✅ 低风险</h3>
                        <p>该患者被评估为<span class="risk-low">低PPI风险</span></p>
                        <p>安全概率: <span class="risk-low">{probability[0]*100:.1f}%</span></p>
                        </div>
                        """, unsafe_allow_html=True)
                
                with col2:
                    # 显示概率
                    chart_data = pd.DataFrame({
                        '分类': ['低风险', '高风险'],
                        '概率': [probability[0]*100, probability[1]*100]
                    })
                    st.bar_chart(chart_data.set_index('分类'), use_container_width=True)
                
                # 临床建议
                st.markdown("---")
                st.subheader("💡 临床建议")
                if prediction == 1:
                    st.warning("""
                    • 建议加强监测和随访
                    • 考虑采取预防性措施
                    • 定期评估患者状况
                    • 与临床医生进行充分沟通
                    """)
                else:
                    st.success("""
                    • 继续常规临床管理
                    • 定期评估
                    • 监测任何不良反应
                    """)
    
    else:  # 批量上传CSV
        st.subheader("📤 批量上传CSV文件")
        
        uploaded_file = st.file_uploader("选择CSV文件", type=['csv'])
        
        if uploaded_file is not None:
            try:
                df = pd.read_csv(uploaded_file)
                
                # 检查必需列
                feature_order = ['WBC', 'RBC', 'HGB', 'HCT', 'MCV', 'MCH', 'MCHC', 'PLT',
                                'LYMPH%', 'MONO%', 'NEUT%', 'EO%', 'BASO%',
                                'LYMPH#', 'MONO#', 'NEUT#', 'EO#', 'BASO#',
                                'RDW-CV', 'PDW', 'MPV', 'PCT', 'P-LCR', 'CRP']
                
                missing_cols = [col for col in feature_order if col not in df.columns]
                
                if missing_cols:
                    st.error(f"❌ CSV缺少以下列: {', '.join(missing_cols)}")
                else:
                    if st.button("🚀 开始批量评估", use_container_width=True):
                        X = df[feature_order]
                        
                        # 预测
                        predictions = model.predict(X)
                        probabilities = model.predict_proba(X)
                        
                        # 创建结果DataFrame
                        results_df = df.copy()
                        results_df['风险等级'] = predictions.map({0: '低风险', 1: '高风险'})
                        results_df['低风险概率(%)'] = (probabilities[:, 0] * 100).round(2)
                        results_df['高风险概率(%)'] = (probabilities[:, 1] * 100).round(2)
                        
                        # 显示结果
                        st.subheader("✅ 评估完成")
                        st.dataframe(results_df[['风险等级', '低风险概率(%)', '高风险概率(%)']], use_container_width=True)
                        
                        # 统计信息
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("总患者数", len(results_df))
                        with col2:
                            high_risk = (predictions == 1).sum()
                            st.metric("高风险患者", high_risk)
                        with col3:
                            low_risk = (predictions == 0).sum()
                            st.metric("低风险患者", low_risk)
                        
                        # 下载结果
                        csv = results_df.to_csv(index=False)
                        st.download_button(
                            label="📥 下载结果 (CSV)",
                            data=csv,
                            file_name="ppi_assessment_results.csv",
                            mime="text/csv"
                        )
            
            except Exception as e:
                st.error(f"❌ 文件处理错误: {str(e)}")

except Exception as e:
    st.error(f"❌ 模型加载错误: {str(e)}")
    st.info("确保 XGB.pkl 文件在应用目录中")

# 页脚信息
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666; font-size: 0.9em'>
    <p>🔬 PPI Risk Assessment Tool v1.0</p>
    <p>此工具仅用于临床参考，不能替代专业医学意见</p>
</div>
""", unsafe_allow_html=True)

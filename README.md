# PPI Risk Assessment for Older Hip Fracture Patients

一个基于机器学习的临床决策支持工具，帮助评估老年髋骨折患者的质子泵抑制剂（PPI）风险。

## 功能特性

✨ **核心功能：**
- 🔍 **单患者评估**：输入实验室检查参数，快速获得PPI风险评估
- 📊 **批量评估**：上传CSV文件进行多患者批量评估
- 📈 **风险可视化**：直观显示风险等级和概率
- 💾 **结果导出**：下载评估结果为CSV格式

## 使用的模型特征

该模型基于24个血液学参数进行预测：

**血液学指标：**
- WBC, RBC, HGB, HCT, MCV, MCH, MCHC, PLT

**细胞分类：**
- LYMPH%, MONO%, NEUT%, EO%, BASO%

**绝对细胞计数：**
- LYMPH#, MONO#, NEUT#, EO#, BASO#

**其他指标：**
- RDW-CV, PDW, MPV, PCT, P-LCR, CRP

## 本地运行

### 前置要求
- Python 3.8+
- pip

### 安装步骤

1. 克隆仓库
```bash
git clone <your-repo-url>
cd ppi-risk-assessment
```

2. 安装依赖
```bash
pip install -r requirements.txt
```

3. 将模型文件放在项目根目录
```bash
# 确保 XGB.pkl 在项目根目录
ls XGB.pkl
```

4. 运行应用
```bash
streamlit run app.py
```

5. 在浏览器中打开 `http://localhost:8501`

## GitHub + Streamlit Cloud 部署

### 快速部署步骤

#### 1. 准备 GitHub 仓库
```bash
# 初始化Git仓库
git init
git add .
git commit -m "Initial commit: PPI Risk Assessment App"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ppi-risk-assessment.git
git push -u origin main
```

#### 2. 在 Streamlit Cloud 上部署

1. 访问 [Streamlit Cloud](https://streamlit.io/cloud)
2. 点击 **"New app"**
3. 连接你的 GitHub 账户
4. 选择仓库：`ppi-risk-assessment`
5. 主要文件：选择 `app.py`
6. 点击 **"Deploy"**

> **注意：** 确保 `XGB.pkl` 被上传到 GitHub 仓库中

#### 3. 自动化部署
- 每次推送到 `main` 分支，应用会自动重新部署
- Streamlit Cloud 会自动安装 `requirements.txt` 中的依赖

## 仓库结构

```
ppi-risk-assessment/
├── app.py                    # Streamlit应用主文件
├── XGB.pkl                   # 训练好的模型
├── requirements.txt          # Python依赖
├── .streamlit/
│   └── config.toml          # Streamlit配置
├── .gitignore               # Git忽略文件
└── README.md                # 此文件
```

## .gitignore 文件

创建 `.gitignore` 文件：
```
__pycache__/
*.pyc
.DS_Store
.streamlit/secrets.toml
```

## 使用指南

### 单患者评估流程
1. 选择侧边栏的"单患者评估"
2. 输入24个血液学参数
3. 点击"进行风险评估"按钮
4. 查看风险等级和概率
5. 获取临床建议

### 批量评估流程
1. 选择侧边栏的"批量上传CSV"
2. 准备CSV文件，包含所有24个特征列
3. 上传CSV文件
4. 点击"开始批量评估"
5. 查看结果并下载CSV

### CSV格式要求

CSV文件必须包含以下列（顺序可任意）：
```
WBC,RBC,HGB,HCT,MCV,MCH,MCHC,PLT,LYMPH%,MONO%,NEUT%,EO%,BASO%,LYMPH#,MONO#,NEUT#,EO#,BASO#,RDW-CV,PDW,MPV,PCT,P-LCR,CRP
```

示例CSV：
```csv
WBC,RBC,HGB,HCT,MCV,MCH,MCHC,PLT,LYMPH%,MONO%,NEUT%,EO%,BASO%,LYMPH#,MONO#,NEUT#,EO#,BASO#,RDW-CV,PDW,MPV,PCT,P-LCR,CRP
7.0,4.5,13.0,39.0,87.0,29.0,33.0,250.0,25.0,7.0,65.0,2.0,1.0,1.8,0.5,4.5,0.15,0.05,12.5,15.0,9.5,0.24,27.0,3.0
```

## 模型信息

- **算法：** XGBoost 分类器
- **特征数：** 24个血液学参数
- **输出：** 二分类（低风险/高风险）
- **预测概率：** 模型输出每个类别的概率

## 免责声明

⚠️ **重要提示：**
- 此工具仅供临床参考，不能替代专业医学意见
- 医疗决策必须由合格的医疗专业人员做出
- 使用此工具时应遵守所有适用的医疗法规和伦理准则
- 患者隐私和数据安全应始终被优先考虑

## 许可证

MIT License - 详见 LICENSE 文件

## 联系方式

如有问题或建议，请提交 Issue 或 Pull Request

---

**Last Updated:** 2024年
**Version:** 1.0.0

import streamlit as st

# --- إعداد الصفحة ---
st.set_page_config(page_title="Optimization Roadmap", layout="wide")

# --- التصميم (CSS) ---
# هذا الكود يحول الصفحة إلى تصميم انفوجرافيك احترافي
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;700;900&display=swap');
    
    * { font-family: 'Cairo', sans-serif; }
    
    .main-title {
        text-align: center;
        color: #2c3e50;
        margin-bottom: 10px;
        font-weight: 900;
        font-size: 3em;
    }
    .subtitle {
        text-align: center;
        color: #7f8c8d;
        margin-bottom: 50px;
        font-size: 1.2em;
    }
    
    /* تصميم الخطوات (Timeline) */
    .timeline {
        position: relative;
        max-width: 900px;
        margin: 0 auto;
    }
    
    /* الخط الرأسي */
    .timeline::after {
        content: '';
        position: absolute;
        width: 6px;
        background-color: #e0e0e0;
        top: 0;
        bottom: 0;
        left: 50%;
        margin-left: -3px;
        border-radius: 3px;
    }
    
    .container {
        padding: 10px 40px;
        position: relative;
        background-color: inherit;
        width: 50%;
        box-sizing: border-box;
    }
    
    .left { left: 0; }
    .right { left: 50%; }
    
    /* الدوائر المرقمة */
    .container::after {
        content: attr(data-step);
        position: absolute;
        width: 50px;
        height: 50px;
        right: -25px;
        background-color: white;
        border: 4px solid #FF9F55;
        top: 15px;
        border-radius: 50%;
        z-index: 1;
        text-align: center;
        line-height: 42px;
        font-weight: bold;
        font-size: 20px;
        color: #555;
    }
    
    .right::after { left: -25px; }
    
    /* محتوى البطاقة */
    .content {
        padding: 20px 30px;
        background-color: white;
        position: relative;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(0,0,0,0.1);
        border-top: 5px solid #FF9F55;
    }
    
    .content h2 { margin-top: 0; font-size: 1.5em; color: #2c3e50; }
    .content p { margin-bottom: 0; color: #666; font-size: 1em; }
    .eng-text { font-family: 'Segoe UI', sans-serif; color: #95a5a6; font-size: 0.9em; font-weight: bold; display: block; margin-bottom: 10px;}
    .math-example { 
        background: #f8f9fa; 
        padding: 10px; 
        border-radius: 8px; 
        margin-top: 10px; 
        text-align: center;
        border: 1px dashed #bdc3c7;
        font-weight: bold;
        color: #2980b9;
        direction: ltr;
    }

    /* ألوان مخصصة لكل خطوة */
    .step1::after { border-color: #e67e22; color: #e67e22; } .c1 { border-top-color: #e67e22; }
    .step2::after { border-color: #e74c3c; color: #e74c3c; } .c2 { border-top-color: #e74c3c; }
    .step3::after { border-color: #9b59b6; color: #9b59b6; } .c3 { border-top-color: #9b59b6; }
    .step4::after { border-color: #3498db; color: #3498db; } .c4 { border-top-color: #3498db; }
    .step5::after { border-color: #27ae60; color: #27ae60; } .c5 { border-top-color: #27ae60; }
    .step6::after { border-color: #f1c40f; color: #f1c40f; } .c6 { border-top-color: #f1c40f; }

    /* تحسينات الموبايل والطباعة */
    @media screen and (max-width: 600px) {
        .timeline::after { left: 31px; }
        .container { width: 100%; padding-left: 70px; padding-right: 25px; }
        .container::after { left: 6px; }
        .left::after, .right::after { left: 6px; }
        .right { left: 0%; }
    }
    
    @media print {
        .stApp { background: white; }
        header, footer, [data-testid="stSidebar"] { display: none !important; }
        .timeline::after { background-color: #ccc !important; -webkit-print-color-adjust: exact; } 
        .content { box-shadow: none; border: 1px solid #ddd; page-break-inside: avoid; }
    }
</style>
""", unsafe_allow_html=True)

# --- المحتوى ---

st.markdown('<h1 class="main-title">استراتيجية حل مسائل القيم القصوى</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Optimization Problems Roadmap | Mr. Ibrahim Eldabour</p>', unsafe_allow_html=True)

# بناء الانفوجرافيك باستخدام HTML
st.markdown("""
<div class="timeline">
  
  <div class="container left step1" data-step="1">
    <div class="content c1">
      <h2>1. افهم وارسم</h2>
      <span class="eng-text">Understand & Draw Diagram</span>
      <p>اقرأ المسألة، حدد المعطيات والمجاهيل. ارسم شكلاً توضيحياً وضع عليه الرموز.</p>
      <div class="math-example">Variables: x (width), y (length)</div>
    </div>
  </div>
  
  <div class="container right step2" data-step="2">
    <div class="content c2">
      <h2>2. دالة الهدف</h2>
      <span class="eng-text">Determine Objective Function</span>
      <p>اكتب معادلة الكمية التي تريد جعلها أكبر ما يمكن (Max) أو أصغر ما يمكن (Min).</p>
      <div class="math-example">Area = x · y</div>
    </div>
  </div>
  
  <div class="container left step3" data-step="3">
    <div class="content c3">
      <h2>3. قيد المسألة</h2>
      <span class="eng-text">Constraint Equation</span>
      <p>ابحث عن المعلومة (رقم) التي تربط بين المتغيرات (مثل طول السياج).</p>
      <div class="math-example">2x + y = 1000</div>
    </div>
  </div>
  
  <div class="container right step4" data-step="4">
    <div class="content c4">
      <h2>4. التوحيد (متغير واحد)</h2>
      <span class="eng-text">Substitute to Reduce Variables</span>
      <p>استخدم القيد للتخلص من أحد المتغيرات، لتصبح دالة الهدف بمتغير واحد فقط.</p>
      <div class="math-example">A(x) = x(1000 - 2x)</div>
    </div>
  </div>
  
  <div class="container left step5" data-step="5">
    <div class="content c5">
      <h2>5. الاشتقاق والنقاط الحرجة</h2>
      <span class="eng-text">Differentiate & Find Critical Points</span>
      <p>اشتق الدالة وساويها بالصفر لإيجاد قيمة x المثلى.</p>
      <div class="math-example">A'(x) = 1000 - 4x = 0 → x=250</div>
    </div>
  </div>
  
  <div class="container right step6" data-step="6">
    <div class="content c6">
      <h2>6. التحقق والحل النهائي</h2>
      <span class="eng-text">Verify & Solve</span>
      <p>تحقق من الإجابة (اختبار المشتقة) ثم عوض لحساب باقي المطاليب.</p>
      <div class="math-example">Max Area = 125,000 ft²</div>
    </div>
  </div>

</div>

<div style="text-align:center; margin-top:30px; color:#bdc3c7;">
    Generated for Mr. Ibrahim Eldabour
</div>
""", unsafe_allow_html=True)

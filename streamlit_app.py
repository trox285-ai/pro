import streamlit as st
import google.generativeai as genai
import os

# --- إعداد الصفحة ---
st.set_page_config(page_title="الميسر البحثي", page_icon="🎓", layout="centered")

# --- التنسيق (CSS بسيط لدعم العربية) ---
st.markdown("""
<style>
    .stTextArea textarea { direction: rtl; }
    .stSelectbox div[data-baseweb="select"] { direction: rtl; }
    p, h1, h2, h3 { direction: rtl; text-align: right; }
    .stAlert { direction: rtl; text-align: right; }
</style>
""", unsafe_allow_html=True)

# --- عنوان التطبيق ---
st.title("🎓 الميسر البحثي الذكي")
st.write("مساعدك الأكاديمي لمراجعة وتدقيق أجزاء البحث العلمي.")

# --- إعداد مفتاح API ---
# سيأخذ المفتاح من إعدادات الاستضافة (Secrets) للأمان
# أو يمكنك وضعه هنا مؤقتاً للتجربة: api_key="YOUR_KEY"
try:
    api_key = st.secrets["GEMINI_API_KEY"]
except:
    # احتياطي لو كنت تجربه على جهازك بدون ملف secrets
    api_key = "ضع_مفتاحك_هنا_للتجربة_المحلية"

genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-flash-latest')

# --- مكتبة الموجهات (نفس العقل السابق) ---
prompts = {
    "المقدمة": "راجع هذه المقدمة وتأكد من التدرج من العام للخاص ووضوح اللغة.",
    "مشكلة البحث": "تأكد أن المشكلة محددة بدقة ومصاغة بشكل تقريري أو تساؤلي واضح.",
    "أهداف البحث": "تأكد أن الأهداف تبدأ بأفعال إجرائية قابلة للقياس (مثل: التعرف على).",
    "منهجية البحث": "تأكد من ملاءمة المنهج المختار لطبيعة الدراسة.",
    "عام": "راجع النص مراجعة لغوية وأكاديمية عامة."
}

# --- الواجهة ---
section = st.selectbox("اختر الجزء الذي تريد تدقيقه:", list(prompts.keys()))

user_text = st.text_area("اكتب النص هنا:", height=200, placeholder="ألصق نص المقدمة أو المشكلة هنا...")

if st.button("✨ اطلب مساعدة الذكاء الاصطناعي"):
    if not user_text or len(user_text) < 20:
        st.warning("⚠️ الرجاء كتابة نص كافٍ (20 حرفاً على الأقل).")
    else:
        with st.spinner('جاري تحليل النص...'):
            try:
                # تجهيز الموجه
                instruction = prompts[section]
                full_prompt = f"""
                أنت مشرف بحثي أكاديمي.
                المهمة: {instruction}
                النص: "{user_text}"
                المطلوب: قدم ملاحظات نقدية بناءة ومختصرة باللغة العربية.
                """
                
                response = model.generate_content(full_prompt)
                
                # عرض النتيجة
                st.success("تم التحليل بنجاح!")
                st.markdown("### 📝 ملاحظات المشرف الذكي:")
                st.info(response.text)
                
            except Exception as e:
                st.error(f"حدث خطأ: {str(e)}")

# --- تذييل ---
st.markdown("---")
st.caption("تم التطوير بواسطة ABOFERAS - 2025")
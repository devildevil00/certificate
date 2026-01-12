import streamlit as st
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from io import BytesIO
import io
from datetime import datetime

st.set_page_config(page_title="Future Classes Certificate", layout="wide")

def create_pdf_certificate(name, course="Python Master Course", date="January 2026"):
    filename = f"future_classes_cert_{name.replace(' ', '_')}.pdf"
    
    packet = io.BytesIO()
    c = canvas.Canvas(packet, pagesize=A4)
    width, height = A4
    
    # Gold gradient background (Google style)
    c.setFillColorRGB(1, 0.95, 0.75)
    c.rect(0, 0, width, height, fill=1)
    
    # Institute Header - FUTURE CLASSES
    c.setFont("Helvetica-Bold", 22)
    c.setFillColorRGB(0.1, 0.2, 0.5)
    c.drawCentredText(width/2, height-80, "FUTURE CLASSES")
    c.setFont("Helvetica-Bold", 14)
    c.drawCentredText(width/2, height-105, "LUCKNOW | UTTAR PRADESH | INDIA")
    
    # Main Title
    c.setFont("Helvetica-Bold", 28)
    c.setFillColorRGB(0.1, 0.1, 0.3)
    c.drawCentredText(width/2, height-160, "CERTIFICATE OF COMPLETION")
    
    # Student Name (Largest & Boldest)
    c.setFont("Helvetica-Bold", 44)
    c.setFillColorRGB(0.08, 0.08, 0.25)
    text_width = c.stringWidth(name.upper(), "Helvetica-Bold", 44)
    c.drawCentredText(width/2, height-260, name.upper())
    
    # Course Achievement
    c.setFont("Helvetica-Bold", 20)
    c.drawCentredText(width/2, height-330, "has successfully completed")
    c.setFont("Helvetica", 22)
    c.setFillColorRGB(0.15, 0.15, 0.4)
    c.drawCentredText(width/2, height-370, f'"{course}"')
    
    # Certificate Details
    cert_num = f"FC-{datetime.now().strftime('%Y%m%d')}-{hash(name) % 10000:04d}"
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredText(width/2, height-430, f"Certificate No: {cert_num}")
    c.setFont("Helvetica", 14)
    c.drawCentredText(width/2, height-460, f"Awarded on: {date}")
    
    # Authorized Signature Section
    c.setFont("Helvetica-Bold", 16)
    c.setFillColorRGB(0.1, 0.2, 0.5)
    c.drawCentredText(width/2, height-520, "Authorized Signature")
    
    # Signature line (Professional look)
    c.setStrokeColorRGB(0.2, 0.3, 0.6)
    c.setLineWidth(2)
    c.line(width/2-100, height-560, width/2+100, height-560)
    
    # Signature Name
    c.setFont("Helvetica", 13)
    c.setFillColorRGB(0.3, 0.3, 0.5)
    c.drawCentredText(width/2, height-585, "Dr. Rajesh Kumar")
    c.drawCentredText(width/2, height-605, "Director, Future Classes")
    
    # Footer Verification
    c.setFont("Helvetica-Oblique", 11)
    c.setFillColorRGB(0.5, 0.5, 0.6)
    c.drawCentredText(width/2, 90, "This certificate is computer-generated and valid without manual signature.")
    c.drawCentredText(width/2, 70, "Verify at: verify.futureclasses.in | contact@futureclasses.in")
    
    # Elegant Gold Border
    c.setStrokeColorRGB(0.85, 0.65, 0.1)
    c.setLineWidth(5)
    c.rect(35, 35, width-70, height-70)
    
    c.save()
    packet.seek(0)
    return packet, filename

# Beautiful Header
st.markdown("""
    <div style='text-align: center; padding: 2.5rem; background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%); 
    color: white; border-radius: 20px; box-shadow: 0 10px 30px rgba(0,0,0,0.3);'>
        <h1 style='margin: 0; font-size: 2.5rem;'>🎓 Future Classes</h1>
        <p style='margin: 0.5rem 0; font-size: 1.3rem;'>Professional Certificate Generator</p>
        <p style='margin: 0; font-size: 1.1rem; opacity: 0.9;'>Instant PDF Download | Lucknow, UP</p>
    </div>
""", unsafe_allow_html=True)

# Input Form
col1, col2 = st.columns([1.2, 1])

with col1:
    st.subheader("📝 Certificate Details")
    
    name = st.text_input("**Full Name** 🎯", placeholder="Enter complete name", help="Student का पूरा नाम")
    course = st.text_input("**Course Name** 📚", value="Advanced Python Development")
    award_date = st.text_input("**Award Date** 📅", value=datetime.now().strftime("%B %Y"))
    
    col_btn1, col_btn2 = st.columns(2)
    with col_btn1:
        if st.button("🚀 Generate Certificate", type="primary", use_container_width=True):
            if name.strip():
                with st.spinner("Generating professional certificate..."):
                    pdf_buffer, filename = create_pdf_certificate(name, course, award_date)
                    
                st.balloons()
                st.success(f"✅ Certificate ready for **{name.upper()}**!")
                
                # Download Button
                st.download_button(
                    label="📥 Download PDF",
                    data=pdf_buffer.getvalue(),
                    file_name=filename,
                    mime="application/pdf",
                    use_container_width=True
                )
            else:
                st.error("❌ Please enter a name!")

with col2:
    st.subheader("✨ Features")
    st.markdown("""
    - **Future Classes** branding
    - Professional signature line
    - Unique certificate number
    - Gold gradient design
    - Instant PDF download
    - Mobile responsive
    """)

# Footer
st.markdown("""
<div style='text-align: center; padding: 2rem; color: #666; border-top: 1px solid #eee; margin-top: 3rem;'>
    <h3>Future Classes 🚀</h3>
    <p>Lucknow, Uttar Pradesh | Building Future Developers</p>
    <p>verify.futureclasses.in | 2026 © Future Classes</p>
</div>
""", unsafe_allow_html=True)

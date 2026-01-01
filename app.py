import streamlit as st
import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="Trợ Lý Thuế AI",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize OpenAI client
@st.cache_resource
def init_openai_client():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return None
    return OpenAI(api_key=api_key)

# Custom CSS for better UI
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #666;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stButton>button {
        width: 100%;
        background-color: #1f77b4;
        color: white;
        font-weight: bold;
        border-radius: 5px;
        padding: 0.5rem 1rem;
    }
    .stButton>button:hover {
        background-color: #1565c0;
    }
    .info-box {
        padding: 1rem;
        border-radius: 5px;
        background-color: #e3f2fd;
        border-left: 4px solid #1f77b4;
        margin: 1rem 0;
    }
    </style>
""", unsafe_allow_html=True)

def main():
    # Header
    st.markdown('<h1 class="main-header">📊 Trợ Lý Thuế AI</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Hỏi bất kỳ câu hỏi nào về thuế, tôi sẽ giúp bạn!</p>', unsafe_allow_html=True)
    
    # Sidebar for settings and info
    with st.sidebar:
        st.header("⚙️ Cài Đặt")
        
        # Check if API key is configured
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            st.success("✅ API Key đã được cấu hình")
        else:
            st.warning("⚠️ API Key chưa được cấu hình")
            st.info("💡 Vui lòng cấu hình API Key trong file .env")
        
        st.divider()
        
        st.header("ℹ️ Thông Tin")
        st.markdown("""
        <div class="info-box">
        <b>Chức năng:</b><br>
        • Tư vấn về các loại thuế<br>
        • Hướng dẫn tính thuế<br>
        • Giải đáp thắc mắc về quy định thuế<br>
        • Hỗ trợ về thủ tục kê khai thuế
        </div>
        """, unsafe_allow_html=True)
        
        st.divider()
        
        st.markdown("""
        ### 📝 Lưu ý
        - Tool này chỉ mang tính chất tham khảo
        - Nên tham khảo ý kiến chuyên gia về thuế cho các vấn đề phức tạp
        - Thông tin có thể thay đổi theo quy định mới
        """)
    
    # Initialize OpenAI client
    client = init_openai_client()
    if not client:
        st.warning("⚠️ Vui lòng cấu hình OpenAI API Key trong file .env để sử dụng ứng dụng.")
        st.info("💡 Bạn có thể lấy API key từ: https://platform.openai.com/api-keys")
        st.code("OPENAI_API_KEY=your_api_key_here", language="bash")
        return
    
    # Initialize chat history
    if "messages" not in st.session_state:
        st.session_state.messages = [
            {
                "role": "system",
                "content": "Bạn là một trợ lý thuế chuyên nghiệp, am hiểu về các quy định thuế tại Việt Nam. Bạn sẽ trả lời các câu hỏi về thuế một cách chính xác, rõ ràng và dễ hiểu. Hãy sử dụng tiếng Việt trong mọi câu trả lời."
            },
            {
                "role": "assistant",
                "content": "Xin chào! Tôi là trợ lý thuế AI của bạn. Tôi có thể giúp bạn với:\n\n• Tư vấn về các loại thuế (VAT, thuế thu nhập cá nhân, thuế doanh nghiệp, v.v.)\n• Hướng dẫn cách tính thuế\n• Giải đáp thắc mắc về quy định thuế\n• Hỗ trợ về thủ tục kê khai thuế\n\nBạn muốn hỏi gì về thuế hôm nay?"
            }
        ]
    
    # Display chat history
    for message in st.session_state.messages:
        if message["role"] != "system":
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Nhập câu hỏi của bạn về thuế..."):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Get assistant response
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            full_response = ""
            
            try:
                # Create a stream for response
                stream = client.chat.completions.create(
                    model="gpt-4o-mini",  # You can change to gpt-4 for better results
                    messages=[
                        {"role": m["role"], "content": m["content"]}
                        for m in st.session_state.messages
                    ],
                    stream=True,
                    temperature=0.7,
                )
                
                # Stream the response
                for chunk in stream:
                    if chunk.choices[0].delta.content is not None:
                        full_response += chunk.choices[0].delta.content
                        message_placeholder.markdown(full_response + "▌")
                
                message_placeholder.markdown(full_response)
                
            except Exception as e:
                error_message = f"❌ Đã xảy ra lỗi: {str(e)}"
                message_placeholder.error(error_message)
                full_response = error_message
        
        # Add assistant response to chat history
        st.session_state.messages.append({"role": "assistant", "content": full_response})
    
    # Clear chat button
    if st.session_state.messages:
        if st.button("🗑️ Xóa lịch sử chat"):
            st.session_state.messages = [
                {
                    "role": "system",
                    "content": "Bạn là một trợ lý thuế chuyên nghiệp, am hiểu về các quy định thuế tại Việt Nam. Bạn sẽ trả lời các câu hỏi về thuế một cách chính xác, rõ ràng và dễ hiểu. Hãy sử dụng tiếng Việt trong mọi câu trả lời."
                },
                {
                    "role": "assistant",
                    "content": "Xin chào! Tôi là trợ lý thuế AI của bạn. Tôi có thể giúp bạn với:\n\n• Tư vấn về các loại thuế (VAT, thuế thu nhập cá nhân, thuế doanh nghiệp, v.v.)\n• Hướng dẫn cách tính thuế\n• Giải đáp thắc mắc về quy định thuế\n• Hỗ trợ về thủ tục kê khai thuế\n\nBạn muốn hỏi gì về thuế hôm nay?"
                }
            ]
            st.rerun()

if __name__ == "__main__":
    main()


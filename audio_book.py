import pyttsx3 # coverts text to speech 
from pypdf import PdfReader

reader = PdfReader('test.pdf')

page = reader.pages[1]

# The rest of your code is correct
text = page.extract_text()

speak = pyttsx3.init()
speak.say(text)
speak.runAndWait()



# import streamlit as st
# from pypdf import PdfReader
# import io

# # --- Configuration ---
# # Setting page configuration for a wider layout
# st.set_page_config(layout="wide", page_title="Streamlit PDF Audiobook Reader")

# def extract_and_compile_text(uploaded_file, start_page):
#     """
#     Reads the PDF file, extracts text starting from the specified page index,
#     and returns the compiled text and the total number of pages.
#     """
#     try:
#         # Use io.BytesIO to read the uploaded file content as a binary stream
#         bytes_data = uploaded_file.getvalue()
#         reader = PdfReader(io.BytesIO(bytes_data))
        
#         total_pages = len(reader.pages)
        
#         # Adjust start_page from 1-based (user input) to 0-based (list index)
#         start_index = start_page - 1
        
#         if start_index < 0 or start_index >= total_pages:
#             st.error(f"Invalid starting page: Please select a page between 1 and {total_pages}.")
#             return None, total_pages
        
#         full_text = []
        
#         # Iterate from the start page index until the end of the document
#         for i in range(start_index, total_pages):
#             page = reader.pages[i]
#             text = page.extract_text()
#             if text:
#                 full_text.append(text)
        
#         return "\n\n".join(full_text), total_pages
    
#     except Exception as e:
#         st.error(f"An error occurred during PDF processing: {e}")
#         return None, 0

# def main():
#     """Main function to run the Streamlit application"""
    
#     st.title("📚 PDF-to-Audiobook Streamlit App")
#     st.markdown("Upload your PDF and select a starting page to extract the text. The extracted text is displayed below. ")

#     # --- Sidebar for Controls ---
#     with st.sidebar:
#         st.header("Upload & Control")
        
#         # File uploader
#         uploaded_file = st.file_uploader(
#             "Choose a PDF file", 
#             type="pdf",
#             help="Upload the PDF you want to convert to speech."
#         )

#         # Starting page input (defaults to 1)
#         start_page = st.number_input(
#             "Start Reading from Page:", 
#             min_value=1, 
#             value=1, 
#             step=1,
#             help="Enter the page number where the reading should begin (1 is the default)."
#         )
        
#         # Button to trigger processing
#         read_button = st.button("Extract Text for Audio")

#     # --- Main Content Area ---
#     if uploaded_file is not None:
#         if read_button:
#             # Show a spinner while processing
#             with st.spinner(f"Extracting text starting from Page {start_page}..."):
                
#                 # Process the PDF
#                 compiled_text, total_pages = extract_and_compile_text(uploaded_file, start_page)
                
#                 if compiled_text:
#                     st.success(f"Text extracted successfully! Total Pages: {total_pages}. Reading from Page {start_page} to {total_pages}.")
                    
#                     st.subheader("Text to be Spoken (Simulated Audio Output)")
                    
#                     # Display the text that would be fed to pyttsx3
#                     st.text_area(
#                         "Extracted Content", 
#                         compiled_text, 
#                         height=400,
#                         help="This is the complete text extracted from the PDF pages, starting from your selected page."
#                     )
                    
#                     # Placeholder for local pyttsx3 execution
#                     st.markdown("""
#                     ---
#                     ### 🎧 Local Audio Integration (For Local Machine Only)
                    
#                     Since this app runs in a cloud environment, it cannot play audio. To hear the content spoken on your local machine, save the script, install the libraries, and insert the following code *after* the text extraction:
                    
#                     ```python
#                     # import pyttsx3
#                     # speak = pyttsx3.init()
#                     # speak.say(compiled_text)
#                     # speak.runAndWait()
#                     ```
#                     """)

# if __name__ == '__main__':
#     main()

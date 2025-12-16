import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
load_dotenv()
import os
import zipfile

os.environ["GOOGLE_API_KEY"] = os.getenv("gemini")

st.set_page_config(page_title="AI website Creation", page_icon="🤖")
st.title("AI AUTOMATION WEBSITE CREATION")

prompt =st.text_area('describe your website template')

if st.button('generate'):
    message=[('system','''you are an expert in web development mainly in frontend.
               so create html, css and java scripts code for creating a frontend based website based on the user prompt
               The output of the code should be in below format :
               --html-- 
               [html code] 
               --html-- 
              
               --css--
               [css code] 
               --css-- 
              
               --js-- 
               [js code] 
               --js--''')]
    
    message.append(('user',prompt))
    model = ChatGoogleGenerativeAI(model='gemini-2.5-flash-lite')
    response = model.invoke(message)

    with open("index.html", "w") as file:
        file.write(response.content.split("--html--")[1])

    with open("style.css", "w") as file:
        file.write(response.content.split("--css--")[1])

    with open("script.js", "w") as file:
        file.write(response.content.split("--html--")[1])

    with zipfile.ZipFile("website.zip", "w") as zip:
        zip.write("index.html")
        zip.write("style.css")
        zip.write("script.js")

    if st.download_button("click to download", data = open("website.zip", "rb"), file_name = "website.zip"):
        st.write("success")
















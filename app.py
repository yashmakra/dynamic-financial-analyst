import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt
import seaborn as sns
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# --- Core LangChain Logic ---
def get_analyst_response(data_head, user_question):
    """
    Generates a data analysis summary and Python code for visualization.
    """
    # Initialize the LLM
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-pro", temperature=0.1)

    # The improved prompt with specific instructions
    template = """
    You are an expert data analyst. A user has provided the head of a pandas DataFrame to show you its structure.
    The full DataFrame is named `df` and is already available in the execution environment.
    **Your summary and code MUST perform calculations on the entire `df` DataFrame, not just on the rows provided in the head.**

    DATA HEAD (This is only a small sample of the full data):
    {data_head}

    USER QUESTION:
    {user_question}

    Based on the data schema and the user's question, provide the following:
    1.  A concise, natural language summary answering the question. **You MUST include the key results and final numbers (like total amounts for each category) calculated from the entire `df`.**
    2.  A Python script that performs the analysis on the full `df` to generate a visualization for the answer.

    IMPORTANT:
    - The Python code should be a complete, executable script.
    - It must include all necessary imports (like pandas, matplotlib.pyplot, seaborn).
    - Assume the full `df` is an existing pandas DataFrame.
    - When creating a seaborn plot, if you use a `palette`, you must also assign a variable to `hue` and set `legend=False`.
    - The script must end with `st.pyplot(fig)` to display the plot in Streamlit.
    - Separate the summary and the Python code with the delimiter '---CODE---'.

    Your Response:
    """
    prompt = PromptTemplate.from_template(template)

    # Create the chain
    chain = prompt | llm | StrOutputParser()

    # Invoke the chain with the inputs
    response = chain.invoke({
        "data_head": data_head,
        "user_question": user_question
    })
    return response

# --- Streamlit User Interface ---
st.set_page_config(layout="wide")
st.title("📈 Dynamic Financial Data Analyst")
st.write("Upload your financial data (CSV) and ask a question to get an analysis and visualization.")

uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Data Preview:")
    
    # Checkbox to toggle between showing the head and the full dataset
    if st.checkbox("Show full dataset"):
        st.dataframe(df)
    else:
        st.dataframe(df.head())

    question = st.text_input("Ask a question about your data:")

    if st.button("Analyze"):
        if question:
            with st.spinner("Analyzing your data..."):
                full_response = get_analyst_response(df.head().to_string(), question)
                
                try:
                    summary, code = full_response.split("---CODE---")
                    
                    st.subheader("Analysis Summary")
                    st.markdown(summary.strip())

                    st.subheader("Generated Visualization")
                    
                    # Clean up the code string from markdown formatting
                    code = code.strip().replace("```python", "").replace("```", "")
                    
                    # Define the scope for the exec function
                    exec_scope = {'df': df, 'st': st}
                    
                    # Execute the LLM-generated code
                    exec(code, exec_scope)
                    
                except Exception as e:
                    st.error(f"An error occurred: {e}")
                    st.text("Raw LLM Output:")
                    st.code(full_response)
        else:
            st.warning("Please enter a question to analyze.")
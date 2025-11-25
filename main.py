import openai
import streamlit as st
import pandas as pd
import re
from concurrent.futures import ThreadPoolExecutor, as_completed
import json

# Set up the Streamlit app
st.title("ChatGPrompt Tester with Dynamic Field Substitution")

# Get the OpenAI API key from the user
api_key = st.text_input("Enter your OpenAI API key", type="password")

# Function to generate response for a single row
def generate_response(row, field_mapping, prompt_template):
    dynamic_prompt = prompt_template
    for placeholder, column_name in field_mapping.items():
        # Substitute the placeholder with the column value
        dynamic_prompt = dynamic_prompt.replace(f'{{{placeholder}}}', str(row[column_name]))

    try:
        # Generate a response for the dynamically filled prompt
        response = client.chat.completions.create(
            model="gpt-4o-mini",  # or another model like "gpt-4"
            messages=[{"role": "user", "content": dynamic_prompt}],
            temperature=0,
        )
        reply = response.choices[0].message.content
        return reply
    except Exception as e:
        return f"Error: {e}"

if api_key:
    client = openai.OpenAI(api_key=api_key)

    # Get user input for the static prompt
    st.header("Test a Single Static Prompt")
    st.write("Use `{field_name}` to create a placeholder for a field that can be dynamically substituted.")
    prompt_template = st.text_area("Enter your static prompt (use placeholders, e.g., `{subject}`):")
    temp_prompt_template = prompt_template
    # Detect placeholders
    placeholders = re.findall(r'\{(.*?)\}', prompt_template)

    # Only show placeholder replacement fields if placeholders are found
    if placeholders:
        st.write("Detected placeholders:")
        placeholder_values = {}
        for placeholder in placeholders:
            # Create an input field for each placeholder
            placeholder_values[placeholder] = st.text_input(f"Enter a value for `{placeholder}`")

        # Replace placeholders with user input
        for placeholder, value in placeholder_values.items():
            temp_prompt_template = temp_prompt_template.replace(f'{{{placeholder}}}', value)
            st.write(temp_prompt_template)

    # Button to generate a response for the static prompt with replaced placeholders
    if st.button("Test Static Prompt"):
        if prompt_template:
            try:
                # Call the OpenAI API using the latest syntax
                response = client.chat.completions.create(
                    model="gpt-4o-mini",  # or another model like "gpt-4"
                    messages=[{"role": "user", "content" : temp_prompt_template}],
                    temperature = 0,
                )
                reply = response.choices[0].message.content
                st.write("### Response")
                st.write(reply)

            except Exception as e:
                st.error(f"An error occurred: {e}")
        else:
            st.warning("Please enter a prompt.")

    st.header("Scale with Dataset and Dynamic Field Substitution")

    # Option to upload a dataset (CSV)
    uploaded_file = st.file_uploader("Upload your dataset (CSV)", type="csv")

    if uploaded_file:
        try:
            # Read the CSV file into a DataFrame
            df = pd.read_csv(uploaded_file, encoding="ISO-8859-1")
            st.write("### Dataset Preview")
            st.write(df.head())

            if placeholders:
                # For each placeholder, allow the user to map it to a column in the dataset
                field_mapping = {}
                for placeholder in placeholders:
                    field_mapping[placeholder] = st.selectbox(f"Select column for `{placeholder}`", df.columns)

                # Button to generate responses for all rows with dynamic substitution
                if st.button("Generate Responses with Dynamic Substitution"):
                    responses = [None] * len(df)  # Pre-allocate a list for responses to maintain order

                    # Create a ThreadPoolExecutor with 6 workers
                    with ThreadPoolExecutor(max_workers=6) as executor:
                        futures = {}

                        # Submit tasks with row index
                        for idx, (_, row) in enumerate(df.iterrows()):
                            futures[executor.submit(generate_response, row, field_mapping, prompt_template)] = idx

                        # Create a progress bar
                        progress_bar = st.progress(0)
                        total_rows = len(df)

                        # Collect the results as they complete
                        for completed_count, future in enumerate(as_completed(futures), start=1):
                            idx = futures[future]  # Get the original index
                            try:
                                responses[idx] = future.result()  # Store response in the correct index
                            except Exception as e:
                                responses[idx] = f"Error: {e}"  # Handle any exceptions

                            # Update the progress bar
                            progress_bar.progress(completed_count / total_rows)

                    # Add responses to the dataframe
                    df['response'] = responses

                    # Show the dataframe with responses
                    st.write("### Dataset with Responses")
                    st.write(df)

                    # Option to download the dataframe with responses
                    csv = df.to_csv(index=False).encode('utf-8')
                    st.download_button(
                        label="Download Responses as CSV",
                        data=csv,
                        file_name="responses.csv",
                        mime="text/csv",
                    )
            else:
                st.warning("No placeholders found in the prompt. Please use `{}` to mark dynamic fields.")

        except Exception as e:
            st.error(f"Error reading the file: {e}")
else:
    st.warning("Please enter your OpenAI API key.")
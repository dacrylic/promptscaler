# PromptScaler

PromptScaler is a lightweight Streamlit application for testing prompts at scale with dynamic field substitution. It allows you to prototype prompts, substitute dynamic fields, and run them across entire datasets using the OpenAI Chat Completions API.

## Features

1. Interactive Prompt Testing
- Write a static prompt containing placeholders such as {field}.
- The application detects placeholders automatically.
- Enter sample values and preview the model’s response.

2. CSV-Based Batch Processing
- Upload a dataset and map placeholders to column names.
- The application replaces placeholders for each row.
- It sends requests to OpenAI in parallel.
- A progress bar tracks completion.
- Responses are appended to the dataset.
- Results are downloadable as CSV.

3. Dynamic Field Substitution
- Use placeholders anywhere in your prompt.
- The system substitutes row values into placeholders automatically.

## Installation

### 1. Clone the repository

    git clone https://github.com/<dacrylic/promptscaler.git
    cd promptscaler

### 2. Create a virtual environment (optional)

    python -m venv .venv
    source .venv/bin/activate      # macOS / Linux
    .venv\Scripts\activate       # Windows

### 3. Install dependencies

    pip install -r requirements.txt

## Running the Application

Run the app using Streamlit:

    streamlit run app.py

Then open the URL shown, usually:

    http://localhost:8501

## Example Workflow

1. Write a prompt containing placeholders such as:

    Classify whether the skill "{skill}" could ever make sense for the job "{job_title}". Return Yes or No.

2. Upload a dataset (CSV) such as:

    job_title,skill
    Data Scientist,Python
    Retail Assistant,TensorFlow

3. Map placeholders to dataset columns.

4. Generate responses and download the output as CSV.

## Configuration

- Default model: gpt-4o-mini
- Temperature: 0
- Thread pool: 6 workers
- CSV encoding assumed: ISO-8859-1

## Project Structure

    promptscaler/
    ├── app.py
    ├── README.md
    ├── LICENSE
    ├── .gitignore
    └── requirements.txt

## License

This project is licensed under the MIT License. See the LICENSE file for details.

## Contributing

Pull requests and issues are welcome.

# 🏥 MediChat Pro - Medical Document Assistant

MediChat Pro is an intelligent AI-powered application that helps users interact with their medical documents through natural language conversations. The application uses advanced language models and vector databases to provide accurate, context-aware responses about medical information.

## ✨ Features

- **PDF Document Processing**: Upload and process multiple medical PDF documents
- **Intelligent Chat Interface**: Ask questions about your medical documents in natural language
- **Vector Search**: Advanced document retrieval using Qdrant vector database
- **AI-Powered Responses**: Get accurate answers using OpenAI's language models
- **Streamlit Web Interface**: User-friendly web application for easy interaction
- **Document Chunking**: Smart text splitting for optimal information retrieval

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- Conda (recommended) or pip
- OpenAI API key
- Qdrant cloud account (optional, for vector database)

### Step 1: Create Virtual Environment

Using Conda (recommended):
```bash
# Create a new conda environment
conda create -n medichat python=3.9

# Activate the environment
conda activate medichat
```

Alternative using venv:
```bash
# Create virtual environment
python -m venv medichat

# Activate virtual environment
# On macOS/Linux:
source medichat/bin/activate
# On Windows:
medichat\Scripts\activate
```

### Step 2: Install Dependencies

```bash
# Install all required packages
pip install -r requirements.txt
```

### Step 3: Configuration Setup

1. **Copy configuration file**:
   ```bash
   cp app/config-dev.py app/config.py
   ```

2. **Edit `app/config.py`** and add your API keys:
   ```python
   # OpenAI Configuration (Required)
   OPENAI_API_KEY = "your_openai_api_key_here"
   
   # Qdrant Configuration (Optional - for vector database)
   QDRANT_URL = "your_qdrant_url_here"
   QDRANT_API_KEY = "your_qdrant_api_key_here"
   
   # Note: EURI_API_KEY is optional as the code has been updated to use OpenAI
   ```

3. **Get your OpenAI API key**:
   - Visit [OpenAI Platform](https://platform.openai.com/api-keys)
   - Create a new API key
   - Copy and paste it into the config file

4. **Optional: Qdrant Vector Database**:
   - Visit [Qdrant Cloud](https://cloud.qdrant.io/)
   - Create a free account and cluster
   - Get your cluster URL and API key

## 🏃‍♂️ Running the Application

### Start the Streamlit App

```bash
# Make sure your virtual environment is activated
conda activate medichat  # or source medichat/bin/activate

# Run the application
streamlit run main.py
```

The application will open in your default web browser at `http://localhost:8501`

## 📖 Usage

1. **Upload Documents**: Use the sidebar to upload your medical PDF documents
2. **Process Documents**: Click "Process Documents" to create the searchable index
3. **Start Chatting**: Ask questions about your medical documents in the chat interface
4. **Get Answers**: The AI will search through your documents and provide relevant answers

## 🏗️ Project Structure

```
MediChat Pro/
├── app/
│   ├── __init__.py
│   ├── chat_utils.py      # Chat model configuration and utilities
│   ├── config.py          # Production configuration (API keys)
│   ├── config-dev.py      # Development configuration template
│   ├── pdf_utils.py       # PDF text extraction utilities
│   ├── ui.py              # Streamlit UI components
│   └── vectorstore_utils.py # Vector database operations
├── main.py                 # Main Streamlit application
├── requirements.txt        # Python dependencies
├── sample_data/           # Sample medical documents for testing
└── README.md              # This file
```

## 🔧 Key Components

### Core Modules

- **`main.py`**: Main Streamlit application with chat interface
- **`app/chat_utils.py`**: OpenAI chat model configuration and response generation
- **`app/pdf_utils.py`**: PDF text extraction and processing
- **`app/vectorstore_utils.py`**: Qdrant vector database operations
- **`app/ui.py`**: Streamlit UI components and styling

### Dependencies

The application uses several key libraries:
- **Streamlit**: Web application framework
- **OpenAI**: Language model API for chat responses
- **LangChain**: Framework for building LLM applications
- **Qdrant**: Vector database for document similarity search
- **PyPDF**: PDF text extraction
- **Sentence Transformers**: Text embedding models

## 🧪 Testing

The project includes sample medical documents in the `sample_data/` folder for testing:
- `medical_history_1.pdf` through `medical_history_6.pdf`

Upload these documents to test the application functionality.

## 🔒 Security Notes

- **Never commit API keys** to version control
- **Use environment variables** in production
- **Keep your OpenAI API key secure** and monitor usage
- **Regularly rotate API keys** for security

## 🐛 Troubleshooting

### Common Issues

1. **Import Errors**: Ensure your virtual environment is activated
2. **API Key Errors**: Verify your OpenAI API key is correct and has sufficient credits
3. **PDF Processing Issues**: Ensure PDFs are not password-protected or corrupted
4. **Memory Issues**: Large documents may require more RAM; consider reducing chunk size

### Getting Help

- Check that all dependencies are installed correctly
- Verify your API keys are valid
- Ensure you have sufficient OpenAI API credits
- Check the Streamlit console for error messages

## 📝 License

This project is for educational and personal use. Please ensure compliance with OpenAI's usage policies and applicable regulations when using medical data.

## 🤝 Contributing

Feel free to submit issues, feature requests, or pull requests to improve the project.

---

**Note**: This application is designed for educational purposes. Always consult healthcare professionals for medical advice and ensure compliance with healthcare data privacy regulations (HIPAA, GDPR, etc.) when using with real patient data.

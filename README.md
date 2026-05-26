# 🔍 Fact Tracker - AI-Powered Fact Checking Engine

An intelligent **Fact-Checking Web Application** that automatically extracts and verifies claims from PDF documents using advanced AI and real-time web search.

## 🚀 Try the live app now!
🌐 Live Demo:
[Fact-Check AI Demo](https://fact-checking-web-app-wjiwwufmgna7vutc4yzf5d.streamlit.app/)


## ✨ Features

- 📄 **PDF Upload & Processing** - Upload any PDF document for analysis
- 🤖 **AI-Powered Claim Extraction** - Automatically identifies verifiable claims:
  - Statistics and numerical data
  - Dates and timelines
  - Named entities with attributed facts
  - Technical/scientific claims
  - Financial figures

- 🔎 **Dual Verification System**:
  - **Groq Llama 3.3 70B** - Advanced claim classification
  - **Tavily Search API** - Real-time fact verification

- 📊 **3-Tier Classification System**:
  - ✅ **Verified** - Claim is accurate (green)
  - ⚠️ **Inaccurate** - Claim is outdated or partially wrong (orange)
  - ❌ **False** - Claim is clearly incorrect (red)

- 🎨 **Beautiful Dark Theme UI** - Modern, professional interface
- 📈 **Summary Dashboard** - Quick overview of all claims analyzed

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Git

### Installation

```bash
# Clone the repository
git clone https://github.com/anmol7240/Fact-Checking-Web-App.git
cd Fact-Checking-Web-App

# Install dependencies
pip install -r requirements.txt

# Create .env file with your API keys
cp .env.example .env
# Edit .env and add your API keys
```

### Run Locally

```bash
streamlit run app.py
```


## 🔑 API Keys Required

| Service | Purpose | Get Here |
|---------|---------|----------|
| **Groq API** | LLM for claim extraction & analysis | [console.groq.com](https://console.groq.com) |
| **Tavily API** | Live web search for verification | [tavily.com](https://tavily.com) |

### Free Tier Limits
- **Groq**: 30 requests/minute
- **Tavily**: 1000 searches/month

## ⚙️ Tech Stack

- **Frontend**: Streamlit
- **AI Engine**: Groq (Llama 3.3 70B)
- **Search**: Tavily API
- **PDF Parsing**: PyMuPDF (fitz)
- **Language**: Python
- **Deployment**: Streamlit Cloud

## 📋 How It Works

```
┌──────────────┐      ┌──────────────┐      ┌──────────────┐      ┌──────────────┐
│   Upload     │ ──▶  │   Extract    │ ──▶  │ Web Search   │ ──▶  │   Report     │
│     PDF      │      │   Claims     │      │  (Tavily)    │      │   Results    │
└──────────────┘      └──────────────┘      └──────────────┘      └──────────────┘
                           │                       │                      │
                           ▼                       ▼                      ▼
                    Stats, Dates,          Live fact              Verified ✅
                    Financial data         checking               Inaccurate ⚠️
                                                                  False ❌
```

## 📁 Project Structure

```
Fact-Checking-Web-App/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env                   # API keys (git-ignored)
├── .env.example           # Template for environment variables
├── .gitignore             # Git configuration
└── README.md              # This file
```

## 🔧 Environment Variables

Create a `.env` file in the project root:

```bash
GROQ_API_KEY=your_groq_api_key_here
TAVILY_API_KEY=your_tavily_api_key_here
```

Or set them as environment variables in your system.

## 📦 Dependencies

```
streamlit
PyMuPDF
groq
tavily-python
pandas
requests
python-dotenv
reportlab
```

## 🎯 Usage

1. **Launch the App**
   ```bash
   streamlit run app.py
   ```

2. **Upload a PDF Document**
   - Click the upload area or drag-and-drop a PDF

3. **Click "ANALYZE & FACT-CHECK →"**
   - The app extracts claims and verifies them

4. **Review Results**
   - See summary statistics
   - Review detailed claim classifications
   - Read explanations for each verdict

## 🔄 How Verification Works

1. **Claim Extraction**: Groq LLM identifies specific, verifiable claims
2. **Initial Analysis**: AI evaluates claim credibility based on knowledge
3. **Web Search**: Tavily searches for current information about the claim
4. **Verification**: AI cross-references search results with the claim
5. **Classification**: Final verdict (Verified/Inaccurate/False) with explanation

## 📈 Future Enhancements

- [ ] Support for DOCX, TXT, and other document formats
- [ ] Multi-language support
- [ ] Export results to CSV/PDF
- [ ] Batch document processing
- [ ] Highlight problematic claims in original PDF
- [ ] Source citation and links
- [ ] User authentication and history

## 🎨 Customization

The app uses custom CSS for styling. Modify the CSS section in `app.py` to customize:
- Color scheme
- Typography
- Layout
- Component styling

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

MIT License - Free for educational and evaluation purposes.

## 🙏 Acknowledgments

- [Groq](https://groq.com) - For high-speed LLM inference
- [Tavily](https://tavily.com) - For real-time web search API
- [Streamlit](https://streamlit.io) - For easy web app deployment
- [PyMuPDF](https://pymupdf.readthedocs.io) - For PDF processing

## 👤 Author

**Anmol**
- GitHub: [@anmol7240](https://github.com/anmol7240)
- Project: [Fact-Checking-Web-App](https://github.com/anmol7240/Fact-Checking-Web-App)

## 📞 Support

For issues, questions, or suggestions:
1. Check existing GitHub issues
2. Create a new issue with detailed description
3. Include error messages and screenshots

---

Built with ❤️ for automated fact-checking

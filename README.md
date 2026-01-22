# Autonomous RFP Response Engine 🚀

![Title](images/title-animation.gif)

> **How I Automated Enterprise Sales Inquiries Using Semantic Router and Multi-Source RAG**

## 📖 Overview

This project is a Proof of Concept (PoC) for an **Autonomous RFP (Request for Proposal) Response Engine**. It solves a common business problem: manual, repetitive, and error-prone RFP responses. 

By leveraging a **Semantic Router**, the system intelligently classifies incoming questions into specific domains (Security, Product, Compliance) and routes them to specialized **RAG (Retrieval-Augmented Generation) Agents**. This ensures that answers are not just generically correct but contextually precise, pulling from the exact right knowledge base.

## 🏗️ Architecture

The system follows a "Route-then-Retrieve" architecture to maximize accuracy and minimize hallucinations.

![Architecture Diagram](images/architecture_diagram.png)

1.  **Ingestion**: RFP questions are fed into the system (CSV/JSON).
2.  **Semantic Routing**: A BERT-based router classifies the question intent.
3.  **Specialized RAG**: The query is routed to a domain-specific node (e.g., Security Node).
4.  **Retrieval**: Relevant context is fetched from isolated vector indices.
5.  **Generation**: A synthesized answer is generated and formatted.

### Agent Workflow
![Sequence Diagram](images/sequence_diagram.png)

## 🛠️ Tech Stack

-   **Python 3.10+**
-   **Semantic Router**: For intent classification.
-   **LangChain / RAG**: for context retrieval and generation.
-   **Rich**: For beautiful terminal output and logging.
-   **Mermaid.js**: For system visualization.

## 🚀 Quick Start

### Prerequisites
- Python 3.10 or higher
- `pip`

### Installation

```bash
# Clone the repository
git clone https://github.com/aniket-work/autonomous-rfp-response-engine.git
cd REPO_NAME

# Install dependencies
pip install -r requirements.txt
```

### Usage

Run the main engine simulation:

```bash
python main.py
```

## 📊 Logic Flow

The core decision logic is visualized below:

![Flow Diagram](images/flow_diagram.png)

## 📝 Disclaimer

The views and opinions expressed here are solely my own and do not represent the views, positions, or opinions of my employer or any organization I am affiliated with. The content is based on my personal experience and experimentation and may be incomplete or incorrect.

---
*Built with ❤️ by [Your Name]*

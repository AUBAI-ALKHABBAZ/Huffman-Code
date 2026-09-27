[huffman_coding_readme.md](https://github.com/user-attachments/files/32711057/huffman_coding_readme.md)
# Huffman Coding Compression System

## 📌 Overview

This repository provides a complete, Object-Oriented Python implementation of the **Huffman Coding** algorithm, a fundamental method for lossless data compression. The project demonstrates the full lifecycle of data compression and decompression, emphasizing clean software architecture, algorithmic logic, and efficient file I/O operations.

## ✨ Features

*   **Object-Oriented Architecture:** Implemented using distinct `Compress` and `Decompress` classes. The `Decompress` class inherently extends `Compress` via inheritance, showcasing excellent modularity and code reuse.
*   **Frequency Serialization:** Automatically calculates and saves character frequencies (mapping ASCII values to occurrences) into a separate file (`frequencies.txt`). This ensures accurate and dynamic reconstruction of the Huffman tree during the decompression phase.
*   **End-to-End Pipeline:** Seamlessly reads raw text from an input file, generates an optimal binary prefix code dictionary, compresses the data into a binary string format, and successfully decodes it back to its original state.
*   **Traceable Encoding:** Outputs the encoded text as a visual binary string (e.g., `101100`), making it an excellent educational tool for understanding prefix codes and tree traversal.

## 🛠️ Technologies & Concepts

*   **Language:** Python 3.x
*   **Core Concepts:**
    *   Object-Oriented Programming (OOP) & Inheritance
    *   Binary Trees & Priority Nodes
    *   Tree Traversal (Recursion)
    *   Hash Maps (Dictionaries)
    *   File I/O Operations

## 🚀 Getting Started

### Prerequisites

*   **Python 3.x** must be installed on your system.
*   No external libraries or dependencies are required.

### Installation

Clone the repository to your local machine:

```bash
git clone https://github.com/AUBAI-ALKHABBAZ/Huffman-Code.git
cd Huffman-Code
```

### Execution

**Step 1: Compression**
Ensure you have an `input.txt` file in the root directory containing the text you wish to compress. Run the compression script:

```bash
python compress.py
```
*This process will read `input.txt` and generate two new files:*
1.  `frequencies.txt` (Stores the character ASCII codes and their frequencies).
2.  `compressed_text.txt` (Stores the final encoded binary sequence).

**Step 2: Decompression**
Once the text is compressed, run the decompression script to reconstruct the original text:

```bash
python decompress.py
```
*This process will read `compressed_text.txt` and `frequencies.txt`, rebuild the Huffman tree, and output the decoded text.*

## 📂 Project Structure

```text
├── compress.py           # Contains the Compress class and tree building logic
├── decompress.py         # Contains the Decompress class (inherits from Compress)
├── input.txt             # Source text file provided by the user
├── frequencies.txt       # Generated: ASCII characters and their exact frequencies
├── compressed_text.txt   # Generated: The final binary encoded output
└── README.md             # Project documentation
```

## 🧠 Algorithmic Complexity

*   **Time Complexity:** $O(N \log N)$ for building the Huffman tree, where $N$ is the number of unique characters.
*   **Space Complexity:** $O(N)$ required to store the character frequencies, the nodes of the Huffman tree, and the prefix code dictionary.

## 👤 Author

**AUBAI AlKhabbaz**  
Mechatronics & IT Engineering  
*   [GitHub Profile](https://github.com/AUBAI-ALKHABBAZ)

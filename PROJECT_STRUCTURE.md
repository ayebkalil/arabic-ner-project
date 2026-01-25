# 📊 Project Structure Overview

## Current Project State (January 25, 2026)

```
c:\Users\ayebk\OneDrive\Desktop\pfe project\
├── 📓 NOTEBOOKS (Training & Inference)
│   ├── ⭐ Arabic_NER_Pipeline.ipynb          [21.45 KB]  NEW - MAIN NOTEBOOK
│   │   └── Complete pipeline with:
│   │       - Data loading & validation
│   │       - Model training with AraBERT
│   │       - Evaluation metrics
│   │       - Inference pipeline
│   │       - Results export
│   │
│   └── 📦 Untitled3 (4) (1).ipynb          [240.29 KB] BACKUP - Original
│       └── (Kept for reference, can be archived)
│
├── 🛠️ UTILITIES & HELPERS
│   └── data_utils.py                        [10.39 KB]
│       - load_iob_file()
│       - save_iob_file()
│       - get_dataset_statistics()
│       - validate_iob_format()
│       - split_dataset()
│       - merge_iob_files()
│
├── 📚 DOCUMENTATION
│   ├── README.md                            [6.70 KB]  COMPREHENSIVE
│   │   - Project overview
│   │   - Setup instructions
│   │   - Configuration guide
│   │   - Usage examples
│   │   - Troubleshooting
│   │
│   ├── QUICKSTART.md                        [5.91 KB]  FAST REFERENCE
│   │   - 5-minute setup
│   │   - Key features
│   │   - Common issues
│   │   - Useful commands
│   │
│   └── IMPROVEMENTS.md                      [9.84 KB]  THIS PROJECT
│       - What was improved
│       - Before/after comparison
│       - Detailed changes
│       - Key takeaways
│
├── 📊 DATASETS
│   ├── normalized_full (2).txt              [865.34 KB] RAW DATA
│   │   - 76,539 lines
│   │   - IOB format
│   │   - Arabic text with entity labels
│   │
│   ├── train.txt                            [~700 KB]  80% split (generated)
│   ├── valid.txt                            [~87 KB]   10% split (generated)
│   └── test.txt                             [~87 KB]   10% split (generated)
│
├── 📋 PROJECT INFO
│   └── sujet Khalil ayeb.docx               [12.84 KB]
│       - Original project description
│       - Research objectives
│       - Methodology
│
└── 🤖 OUTPUT DIRECTORY (created after training)
    └── arabic_ner_model/
        ├── final_model/
        │   ├── config.json                  Model configuration
        │   ├── pytorch_model.bin            Model weights (~400 MB)
        │   ├── tokenizer.json               Tokenizer
        │   ├── tokenizer_config.json        Tokenizer config
        │   └── special_tokens_map.json      Special tokens
        │
        ├── checkpoint-100/
        ├── checkpoint-200/
        └── checkpoint-300/                  Training checkpoints
        
        ├── training_args.bin                Training configuration
        ├── trainer_state.json               Training state
        └── test_results.csv                 Evaluation metrics
```

---

## File Descriptions

### 📓 Notebooks

#### `Arabic_NER_Pipeline.ipynb` ⭐ **[NEW - USE THIS]**
- **Purpose**: Complete NER training pipeline
- **Size**: 21 KB
- **Content**: 9 organized sections
- **Sections**:
  1. Installation & imports
  2. Configuration setup
  3. Data loading & preprocessing
  4. Tokenization & alignment
  5. Model setup & training
  6. Evaluation
  7. Inference on new text
  8. Model saving
  9. Summary & next steps

**Key Features**:
- ✅ Type hints on all functions
- ✅ Comprehensive docstrings
- ✅ Error handling
- ✅ Configuration dictionary
- ✅ Production-ready inference
- ✅ CSV export of results

#### `Untitled3 (4) (1).ipynb` 📦 [BACKUP]
- **Purpose**: Original implementation
- **Size**: 240 KB
- **Status**: Redundant with improved notebook
- **Action**: Can be archived/deleted

---

### 🛠️ Utilities

#### `data_utils.py`
- **Purpose**: Reusable data handling functions
- **Size**: 10 KB
- **Language**: Python
- **Key Functions**:

```python
# Load & Save
load_iob_file(filepath)                    # Read IOB format
save_iob_file(sentences, filepath)        # Write IOB format

# Analysis
get_dataset_statistics(sentences)         # Calculate stats
print_statistics(stats)                   # Pretty print

# Validation & Processing
validate_iob_format(filepath)              # Check format
split_dataset(input, output_dir)           # Create splits
merge_iob_files(inputs, output)            # Combine files
```

**Usage Example**:
```python
from data_utils import *

# Load data
sentences = load_iob_file('normalized_full (2).txt')

# Get statistics
stats = get_dataset_statistics(sentences)
print_statistics(stats)

# Split dataset
split_dataset('normalized_full (2).txt', 
              train_ratio=0.8, 
              val_ratio=0.1, 
              test_ratio=0.1)
```

---

### 📚 Documentation

#### `README.md` - Complete Documentation
- **Size**: 7 KB
- **Sections**:
  - Project overview
  - Features list
  - Entity types
  - Project structure
  - Setup instructions
  - Usage guide
  - Configuration reference
  - Troubleshooting
  - Model performance
  - Next steps
  - References

**Best for**: Full understanding of the project

#### `QUICKSTART.md` - Quick Reference
- **Size**: 6 KB
- **Sections**:
  - 5-minute quick start
  - Improvements summary
  - Key features
  - Troubleshooting
  - Useful commands
  - Resources

**Best for**: Getting started quickly

#### `IMPROVEMENTS.md` - This Document
- **Size**: 10 KB
- **Sections**:
  - Summary of improvements
  - Before/after comparison
  - Key improvements
  - Project structure
  - Configuration
  - Performance expectations
  - Next steps

**Best for**: Understanding what changed

---

### 📊 Data Files

#### `normalized_full (2).txt`
- **Size**: 865 KB
- **Format**: IOB (Inside-Outside-Begin)
- **Lines**: 76,539
- **Content**: Arabic text with entity labels
- **Example**:
```
محمد B-PER
علي I-PER
يعمل O
في O
شركة O
مايكروسوفت B-ORG
في O
الرياض B-LOC

(empty line between sentences)
```

#### `train.txt`, `valid.txt`, `test.txt`
- **Generated**: After running split_dataset()
- **Format**: Same IOB format as raw data
- **Splits**: 80% / 10% / 10%
- **Purpose**: Training/validation/testing

---

## Entity Label Mapping

```
Index | Label    | Type
------|----------|------------------
0     | O        | Non-entity
1     | B-PER    | Begin Person
2     | I-PER    | Inside Person
3     | B-ORG    | Begin Organization
4     | I-ORG    | Inside Organization
5     | B-LOC    | Begin Location
6     | I-LOC    | Inside Location
7     | B-MIS    | Begin Miscellaneous
8     | I-MIS    | Inside Miscellaneous
```

---

## How Each File Is Used

### During Development
```
📝 Editing Code
↓
Arabic_NER_Pipeline.ipynb  ← Main file to edit
↓
data_utils.py            ← Import utility functions
↓
README.md                ← Reference documentation
QUICKSTART.md            ← Quick lookup
```

### During Training
```
📊 Loading Data
↓
normalized_full (2).txt  ← Read raw data
↓
data_utils.py: split_dataset()  ← Split data
↓
train.txt, valid.txt, test.txt  ← Train the model
↓
Arabic_NER_Pipeline.ipynb: train()
↓
arabic_ner_model/        ← Model saved here
```

### During Inference
```
🔍 Making Predictions
↓
Arabic_NER_Pipeline.ipynb: predict_entities()
↓
model: arabic_ner_model/final_model/
tokenizer: arabic_ner_model/final_model/
↓
results: pandas DataFrame
↓
display or export to CSV
```

---

## Size Analysis

| Category | Files | Total Size | Notes |
|----------|-------|-----------|-------|
| **Code** | 2 | 31.8 KB | Notebooks + utilities |
| **Documentation** | 3 | 22.5 KB | Guides + descriptions |
| **Data** | 1 | 865.3 KB | Raw dataset |
| **Metadata** | 1 | 12.8 KB | Project info |
| **TOTAL** | 7 | ~934 KB | Before model training |
| *After training* | +5 | ~1.2 GB | Model weights + checkpoints |

---

## Quick Navigation

### I want to...

**🚀 Start training immediately**
→ Open `Arabic_NER_Pipeline.ipynb`

**📚 Understand the project**
→ Read `README.md`

**⚡ Get started quickly**
→ Read `QUICKSTART.md`

**🔧 Preprocess my data**
→ Use `data_utils.py`

**📊 Analyze dataset**
→ Run `data_utils.get_dataset_statistics()`

**🤖 Make predictions**
→ Use `Arabic_NER_Pipeline.ipynb` inference section

**❓ Troubleshoot issues**
→ Check `README.md` or `QUICKSTART.md`

**💡 Understand improvements**
→ Read `IMPROVEMENTS.md`

---

## Next: Running the Project

### Step 1: Verify Data ✓
```bash
python data_utils.py normalized_full.txt
```

### Step 2: Split Data ✓
```python
from data_utils import split_dataset
split_dataset('normalized_full (2).txt')
```

### Step 3: Open Notebook ✓
- Open `Arabic_NER_Pipeline.ipynb` in VS Code

### Step 4: Run All Cells ✓
- Click "Run All" to train model

### Step 5: Use Predictions ✓
- Use inference pipeline for new text

---

## File Relationships

```
Inputs
  ↓
[normalized_full (2).txt] ← Raw data
  ↓
[data_utils.py] ← Process
  ↓
[train.txt] [valid.txt] [test.txt] ← Splits
  ↓
[Arabic_NER_Pipeline.ipynb] ← Train & evaluate
  ↓
[arabic_ner_model/]
  ├── final_model/ ← Best weights
  ├── checkpoints/ ← Progress
  └── test_results.csv ← Metrics
  ↓
[Predictions] → Use anywhere
```

---

## Maintenance Notes

### Keep
- ✅ `Arabic_NER_Pipeline.ipynb` - Main code
- ✅ `data_utils.py` - Utilities
- ✅ All documentation files
- ✅ `normalized_full (2).txt` - Raw data

### Can Archive
- 📦 `Untitled3 (4) (1).ipynb` - Backup of original
- 📦 Generated split files (can recreate)

### Will Generate After Training
- 🤖 `arabic_ner_model/` directory
- 📊 Checkpoints and final weights
- 📈 `test_results.csv`

---

**Project Version**: 2.0 (Improved)  
**Status**: ✅ Ready for Training  
**Last Updated**: January 25, 2026

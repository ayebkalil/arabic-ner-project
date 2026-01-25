# 🚀 Quick Start Guide - Arabic NER Project

## What Has Been Improved

### ✨ Major Improvements
1. **Removed Duplicate Files**: Deleted `Untitled3 (1) (1).ipynb` (was identical to another)
2. **Created New Unified Notebook**: `Arabic_NER_Pipeline.ipynb` - organized, documented, production-ready
3. **Added Data Utilities**: `data_utils.py` - helper functions for data preprocessing
4. **Comprehensive Documentation**: `README.md` - complete project documentation
5. **Better Error Handling**: Robust validation and informative error messages
6. **Added Inference Pipeline**: Ready-to-use prediction code
7. **Code Organization**: Logical sections with clear documentation

---

## 5-Minute Quick Start

### Step 1: Prepare Your Data
```bash
# If you have the raw dataset, split it into train/valid/test
python data_utils.py normalized_full.txt

# Then split it:
# From Python:
from data_utils import split_dataset
split_dataset('normalized_full.txt', output_dir='.')
```

### Step 2: Open the Notebook
Open `Arabic_NER_Pipeline.ipynb` in VS Code or Jupyter

### Step 3: Run Training
1. Install dependencies (first cell)
2. Run all cells in order
3. Model will train and save to `arabic_ner_model/`

### Step 4: Use for Predictions
```python
from transformers import pipeline

# Load trained model
ner = pipeline('ner', model='./arabic_ner_model/final_model')

# Predict on new text
text = "محمد يعمل في شركة مايكروسوفت"
predictions = ner(text)

for pred in predictions:
    print(f"{pred['word']}: {pred['entity_group']}")
```

---

## Project Files Overview

| File | Purpose | Size |
|------|---------|------|
| `Arabic_NER_Pipeline.ipynb` | **Main notebook** - Complete training pipeline | 21 KB |
| `data_utils.py` | Helper functions for data processing | 10 KB |
| `README.md` | Full documentation | 7 KB |
| `normalized_full (2).txt` | Raw dataset (76K lines) | 865 KB |
| `Untitled3 (4) (1).ipynb` | Original notebook (archived) | 240 KB |
| `sujet Khalil ayeb.docx` | Project description | 13 KB |

---

## Key Features

### 🤖 Model
- **Architecture**: AraBERT (Arabic BERT)
- **Task**: Named Entity Recognition (Token Classification)
- **Entities**: PER, ORG, LOC, MIS + O (non-entity)

### 📊 Data Processing
- ✅ Load IOB format files
- ✅ Validate data integrity
- ✅ Calculate statistics
- ✅ Split into train/valid/test
- ✅ Handle edge cases

### 🎯 Training
- ✅ Configurable hyperparameters
- ✅ Early stopping based on F1 score
- ✅ Checkpoint saving
- ✅ Evaluation on validation set

### 📈 Evaluation
- ✅ Precision, Recall, F1, Accuracy
- ✅ Per-entity metrics
- ✅ Confusion analysis
- ✅ CSV export

### 🔍 Inference
- ✅ Batch predictions
- ✅ Confidence scores
- ✅ Entity span detection
- ✅ Production-ready pipeline

---

## Configuration

All settings are in one place. Edit `CONFIG` dictionary:

```python
CONFIG = {
    'model_name': 'aubmindlab/bert-base-arabertv02',  # Can change model
    'output_dir': './arabic_ner_model',               # Output location
    'max_length': 128,                                # Token limit
    'learning_rate': 2e-5,                            # Fine-tuning rate
    'per_device_batch_size': 16,                      # Batch size
    'num_epochs': 6,                                  # Training epochs
    'eval_steps': 100,                                # Eval frequency
}
```

---

## Troubleshooting

### ❌ "train.txt not found"
✅ Run data splitting:
```python
from data_utils import split_dataset
split_dataset('normalized_full (2).txt')
```

### ❌ Out of Memory
✅ Reduce batch size in CONFIG:
```python
'per_device_batch_size': 8  # Instead of 16
```

### ❌ Low F1 Score
✅ Try:
- Increase epochs: `'num_epochs': 10`
- Lower learning rate: `'learning_rate': 1e-5`
- Add more training data

### ❌ Inference is slow
✅ Try:
```python
ner = pipeline('ner', model=path, device=0)  # Use GPU
```

---

## Next Steps

### Short Term
- [ ] Train model on full dataset
- [ ] Evaluate on test set
- [ ] Fine-tune hyperparameters
- [ ] Test on real-world Arabic text

### Medium Term
- [ ] Deploy model to Hugging Face Hub
- [ ] Create REST API (FastAPI)
- [ ] Build web interface
- [ ] Conduct error analysis

### Long Term
- [ ] Train custom AraBERT model
- [ ] Add multi-language support
- [ ] Create annotation tool
- [ ] Build production dashboard

---

## Useful Commands

### Use data utilities:
```bash
# Validate data format
python data_utils.py normalized_full.txt

# In Python:
from data_utils import *

# Load and analyze
sentences = load_iob_file('train.txt')
stats = get_dataset_statistics(sentences)
print_statistics(stats)

# Validate format
validate_iob_format('train.txt')

# Split dataset
split_dataset('normalized_full (2).txt', output_dir='.')

# Merge files
merge_iob_files(['file1.txt', 'file2.txt'], 'merged.txt')
```

---

## Resources

📚 **Learning**
- [AraBERT Paper](https://arxiv.org/abs/2003.00104)
- [Hugging Face Course](https://huggingface.co/course)
- [NER Guide](https://huggingface.co/tasks/token-classification)

🔧 **Tools**
- [Hugging Face Hub](https://huggingface.co)
- [Model Card Generator](https://huggingface.co/spaces/huggingface/Model_Cards_Writing_Tool)
- [Argilla](https://www.argilla.io) - Annotation tool

📖 **Documentation**
- [Transformers API](https://huggingface.co/docs/transformers)
- [Datasets API](https://huggingface.co/docs/datasets)
- [IOB Format](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging))

---

## Support

If you encounter issues:
1. Check README.md for detailed docs
2. Review error messages carefully
3. Verify data format with `data_utils.py`
4. Check Hugging Face forums
5. Review your Arabic text encoding

---

**Happy Training! 🎉**

*Last Updated: January 2026*

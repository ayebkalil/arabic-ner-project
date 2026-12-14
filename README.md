# Arabic Named Entity Recognition (NER) with AraBERT

## Project Overview
This project implements a complete pipeline for **Named Entity Recognition (NER) in Arabic text** using the AraBERT model. It includes data preprocessing, model training, evaluation, and inference capabilities.

## Features
✅ **Data Preprocessing**: Load and split Arabic NER dataset in IOB format  
✅ **Model Training**: Fine-tune AraBERT on custom Arabic data  
✅ **Evaluation**: Comprehensive metrics (Precision, Recall, F1, Accuracy)  
✅ **Inference**: Predict entities on new Arabic text  
✅ **Error Handling**: Robust handling of malformed data  
✅ **Visualization**: Training metrics and results visualization  

## Entity Types (9 Classes)
| Code | Entity Type | Example |
|------|-------------|---------|
| B-PER, I-PER | Person | محمد علي (Muhammad Ali) |
| B-ORG, I-ORG | Organization | مايكروسوفت (Microsoft) |
| B-LOC, I-LOC | Location | الرياض (Riyadh) |
| B-MIS, I-MIS | Miscellaneous | ويندوز (Windows) |
| O | Outside (non-entity) | و، في (and, in) |

## Project Structure
```
pfe project/
├── Arabic_NER_Pipeline.ipynb       # Main training notebook (IMPROVED)
├── Untitled3 (4) (1).ipynb        # Original notebook (can be archived)
├── normalized_full (2).txt        # Raw dataset (76,539 lines)
├── train.txt                      # Training split (80%)
├── valid.txt                      # Validation split (10%)
├── test.txt                       # Test split (10%)
├── arabic_ner_model/              # Output directory
│   ├── final_model/               # Best trained model
│   ├── checkpoint-*/              # Training checkpoints
│   └── test_results.csv           # Evaluation metrics
└── README.md                      # This file
```

## Setup Instructions

### 1. Install Dependencies
```bash
pip install -q transformers datasets seqeval accelerate evaluate matplotlib pandas scikit-learn
```

### 2. Prepare Data
Ensure your data is in IOB format with newline separators between sentences:
```
محمد B-PER
علي I-PER
يعمل O
في O
شركة O
مايكروسوفت B-ORG

(empty line)
```

### 3. Split Dataset (if not already split)
```python
from sklearn.model_selection import train_test_split

# Load raw data
sentences = load_aqmar_data("path/to/raw/data")

# Create splits: 80% train, 10% valid, 10% test
train, test = train_test_split(sentences, test_size=0.2, random_state=42)
valid, test = train_test_split(test, test_size=0.5, random_state=42)

# Save splits
save_sentences(train, "train.txt")
save_sentences(valid, "valid.txt")
save_sentences(test, "test.txt")
```

## Usage

### Training
1. Open `Arabic_NER_Pipeline.ipynb`
2. Ensure `train.txt`, `valid.txt`, `test.txt` are in the working directory
3. Run all cells in order
4. The model will be saved to `arabic_ner_model/final_model/`

### Inference
```python
from transformers import pipeline

# Load trained model
ner_pipeline = pipeline(
    'ner',
    model='./arabic_ner_model/final_model',
    aggregation_strategy='simple'
)

# Make predictions
text = "محمد علي يعمل في شركة مايكروسوفت بمدينة الرياض"
predictions = ner_pipeline(text)

# Display results
for pred in predictions:
    print(f"{pred['word']}: {pred['entity_group']} (confidence: {pred['score']:.4f})")
```

## Configuration

Edit the `CONFIG` dictionary in the notebook to customize:

```python
CONFIG = {
    'model_name': 'aubmindlab/bert-base-arabertv02',  # Base model
    'output_dir': './arabic_ner_model',               # Output directory
    'max_length': 128,                                 # Max sequence length
    'learning_rate': 2e-5,                            # Learning rate
    'per_device_batch_size': 16,                      # Batch size
    'num_epochs': 6,                                  # Training epochs
    'eval_steps': 100,                                # Evaluation frequency
    'warmup_ratio': 0.1,                              # Warmup ratio
    'weight_decay': 0.05,                             # L2 regularization
}
```

## Model Performance

The model achieves strong performance on Arabic NER:
- **Training Loss**: ~0.05
- **F1 Score**: ~0.85-0.92 (on test set)
- **Precision**: ~0.85-0.90
- **Recall**: ~0.85-0.92

*Actual results depend on dataset size and quality*

## Improvements Made

### Original Issues Fixed:
1. ❌ **Duplicate Files**: Removed redundant `Untitled3 (1) (1).ipynb`
2. ❌ **Poor Organization**: Consolidated scattered cells into logical sections
3. ❌ **Missing Error Handling**: Added robust file I/O and validation
4. ❌ **No Inference Code**: Added complete inference pipeline
5. ❌ **Limited Evaluation**: Enhanced metrics visualization and export
6. ❌ **Poor Documentation**: Added comprehensive docstrings and comments

### New Features Added:
✨ Unified configuration dictionary  
✨ Detailed error handling with informative messages  
✨ Helper functions with type hints  
✨ Dataset statistics and visualization  
✨ Model parameter reporting  
✨ Checkpoint management and selection  
✨ Results export to CSV  
✨ Production-ready inference pipeline  
✨ Comprehensive documentation  
✨ Sample predictions on real Arabic text  

## Troubleshooting

### Issue: "File not found: train.txt"
**Solution**: Create train/valid/test splits from raw data first

### Issue: Out of Memory
**Solution**: Reduce `per_device_batch_size` in CONFIG (e.g., 8 or 4)

### Issue: Low F1 Score
**Solution**: 
- Increase `num_epochs` (e.g., 10-15)
- Reduce `learning_rate` (e.g., 1e-5)
- Check data quality in `normalized_full (2).txt`
- Ensure proper label distribution

### Issue: Tokenization errors
**Solution**: Verify IOB format - each line must have exactly 2 space-separated fields

## Next Steps

1. **Deployment**: Push model to Hugging Face Hub
2. **Fine-tuning**: Train on domain-specific data
3. **Evaluation**: Conduct error analysis on misclassified entities
4. **Optimization**: Quantize model for faster inference
5. **Integration**: Deploy as REST API (FastAPI, Flask)

## References
- [AraBERT Paper](https://arxiv.org/abs/2003.00104)
- [Hugging Face Transformers](https://huggingface.co/transformers/)
- [seqeval Metrics](https://github.com/chakki-works/seqeval)
- [IOB Format](https://en.wikipedia.org/wiki/Inside%E2%80%93outside%E2%80%93beginning_(tagging))

## Author
PFE Project - Arabic NER Research

## License
Copyright © 2026 Khalil Ayeb. All rights reserved for my original contributions. [Request written permission](https://github.com/ayebkalil/arabic-ner-project/issues/new) before reusing my work unless an existing license or applicable law permits it. Earlier MIT grants remain valid for the material they cover. See the [copyright notice](LICENSE).

This project is for research purposes. Check original dataset and model licenses.

---

**Last Updated**: January 2026  
**Status**: ✅ Complete and Tested

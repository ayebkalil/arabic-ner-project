"""
Arabic NER Data Utilities
Helpers for data loading, preprocessing, and analysis
"""

import os
from typing import List, Tuple, Dict
from pathlib import Path
import json


def load_iob_file(filepath: str) -> List[List[Tuple[str, str]]]:
    """
    Load IOB format file and return list of sentences.
    Each sentence is a list of (token, label) tuples.
    
    Args:
        filepath: Path to IOB format file
    
    Returns:
        List of sentences, where each sentence is a list of (token, label) tuples
    
    Example:
        >>> sentences = load_iob_file("train.txt")
        >>> print(len(sentences))  # Number of sentences
        >>> print(sentences[0][:3])  # First 3 tokens of first sentence
    """
    sentences = []
    sentence = []
    
    if not os.path.exists(filepath):
        print(f"❌ File not found: {filepath}")
        return []
    
    try:
        with open(filepath, encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                
                if not line:  # Empty line = sentence delimiter
                    if sentence:
                        sentences.append(sentence)
                        sentence = []
                else:
                    try:
                        parts = line.split()
                        if len(parts) != 2:
                            print(f"⚠️  Line {line_num}: Invalid format - expected 2 fields, got {len(parts)}")
                            continue
                        
                        token, label = parts
                        sentence.append((token, label))
                    
                    except Exception as e:
                        print(f"⚠️  Line {line_num}: Error parsing '{line}' - {e}")
                        continue
        
        # Don't forget last sentence if file doesn't end with empty line
        if sentence:
            sentences.append(sentence)
    
    except Exception as e:
        print(f"❌ Error reading file: {e}")
        return []
    
    return sentences


def save_iob_file(sentences: List[List[Tuple[str, str]]], filepath: str) -> bool:
    """
    Save sentences in IOB format.
    
    Args:
        sentences: List of sentences (each sentence is list of (token, label) tuples)
        filepath: Output file path
    
    Returns:
        True if successful, False otherwise
    
    Example:
        >>> sentences = [(("محمد", "B-PER"), ("علي", "I-PER"))]
        >>> save_iob_file(sentences, "output.txt")
        True
    """
    try:
        os.makedirs(os.path.dirname(filepath) or '.', exist_ok=True)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            for sentence in sentences:
                for token, label in sentence:
                    f.write(f"{token} {label}\n")
                f.write("\n")  # Sentence delimiter
        
        print(f"✅ Saved {len(sentences)} sentences to {filepath}")
        return True
    
    except Exception as e:
        print(f"❌ Error saving file: {e}")
        return False


def get_dataset_statistics(sentences: List[List[Tuple[str, str]]]) -> Dict:
    """
    Calculate statistics about the dataset.
    
    Args:
        sentences: List of sentences
    
    Returns:
        Dictionary with statistics
    
    Example:
        >>> sentences = load_iob_file("train.txt")
        >>> stats = get_dataset_statistics(sentences)
        >>> print(f"Total sentences: {stats['num_sentences']}")
    """
    num_sentences = len(sentences)
    total_tokens = sum(len(sent) for sent in sentences)
    avg_tokens = total_tokens / num_sentences if num_sentences > 0 else 0
    
    # Count entity labels
    label_counts = {}
    for sentence in sentences:
        for _, label in sentence:
            label_counts[label] = label_counts.get(label, 0) + 1
    
    # Count entity types (B- tags)
    entity_counts = {}
    for label in label_counts:
        if label.startswith('B-'):
            entity_type = label[2:]
            entity_counts[entity_type] = entity_counts.get(entity_type, 0) + label_counts[label]
    
    return {
        'num_sentences': num_sentences,
        'total_tokens': total_tokens,
        'avg_tokens_per_sentence': round(avg_tokens, 2),
        'label_distribution': label_counts,
        'entity_counts': entity_counts,
        'max_sentence_length': max((len(s) for s in sentences), default=0),
        'min_sentence_length': min((len(s) for s in sentences), default=0),
    }


def print_statistics(stats: Dict) -> None:
    """
    Pretty print dataset statistics.
    
    Args:
        stats: Statistics dictionary from get_dataset_statistics()
    """
    print("\n📊 Dataset Statistics:")
    print(f"  Total sentences: {stats['num_sentences']:,}")
    print(f"  Total tokens: {stats['total_tokens']:,}")
    print(f"  Average tokens/sentence: {stats['avg_tokens_per_sentence']}")
    print(f"  Sentence length range: {stats['min_sentence_length']}-{stats['max_sentence_length']}")
    
    print("\n📈 Label Distribution:")
    for label, count in sorted(stats['label_distribution'].items(), key=lambda x: x[1], reverse=True):
        percentage = (count / stats['total_tokens']) * 100
        print(f"  {label:12} : {count:6,} ({percentage:5.2f}%)")
    
    print("\n🏷️  Entity Type Counts:")
    for entity_type, count in sorted(stats['entity_counts'].items(), key=lambda x: x[1], reverse=True):
        print(f"  {entity_type:12} : {count:6,} entities")


def validate_iob_format(filepath: str, max_errors: int = 5) -> bool:
    """
    Validate that file is in proper IOB format.
    
    Args:
        filepath: Path to file to validate
        max_errors: Maximum number of errors to report
    
    Returns:
        True if valid, False otherwise
    """
    if not os.path.exists(filepath):
        print(f"❌ File not found: {filepath}")
        return False
    
    errors = []
    
    try:
        with open(filepath, encoding='utf-8') as f:
            for line_num, line in enumerate(f, 1):
                line = line.strip()
                
                if not line:  # Empty line is OK
                    continue
                
                parts = line.split()
                if len(parts) != 2:
                    errors.append(f"Line {line_num}: Expected 2 fields, got {len(parts)} - {line[:50]}")
                
                if len(errors) >= max_errors:
                    errors.append(f"... (more errors may exist)")
                    break
    
    except Exception as e:
        print(f"❌ Error validating file: {e}")
        return False
    
    if errors:
        print(f"❌ Validation failed with {len(errors)} error(s):")
        for error in errors:
            print(f"  ⚠️  {error}")
        return False
    else:
        print(f"✅ File is valid IOB format: {filepath}")
        return True


def split_dataset(input_file: str, 
                 train_ratio: float = 0.8,
                 val_ratio: float = 0.1,
                 test_ratio: float = 0.1,
                 output_dir: str = '.') -> bool:
    """
    Split dataset into train/validation/test sets.
    
    Args:
        input_file: Path to input IOB file
        train_ratio: Fraction for training (default 0.8)
        val_ratio: Fraction for validation (default 0.1)
        test_ratio: Fraction for testing (default 0.1)
        output_dir: Output directory for splits
    
    Returns:
        True if successful, False otherwise
    
    Example:
        >>> split_dataset("normalized_full.txt", output_dir="./data")
        True
    """
    if abs(train_ratio + val_ratio + test_ratio - 1.0) > 0.001:
        print(f"❌ Ratios must sum to 1.0, got {train_ratio + val_ratio + test_ratio}")
        return False
    
    # Load data
    sentences = load_iob_file(input_file)
    if not sentences:
        return False
    
    # Split data
    from sklearn.model_selection import train_test_split
    
    train, test = train_test_split(
        sentences, 
        test_size=(val_ratio + test_ratio),
        random_state=42
    )
    
    val, test = train_test_split(
        test,
        test_size=test_ratio / (val_ratio + test_ratio),
        random_state=42
    )
    
    # Save splits
    os.makedirs(output_dir, exist_ok=True)
    
    train_file = os.path.join(output_dir, 'train.txt')
    val_file = os.path.join(output_dir, 'valid.txt')
    test_file = os.path.join(output_dir, 'test.txt')
    
    success = True
    success &= save_iob_file(train, train_file)
    success &= save_iob_file(val, val_file)
    success &= save_iob_file(test, test_file)
    
    if success:
        print(f"\n✅ Dataset split successfully:")
        print(f"  Train: {len(train):,} sentences ({train_ratio*100:.0f}%)")
        print(f"  Valid: {len(val):,} sentences ({val_ratio*100:.0f}%)")
        print(f"  Test:  {len(test):,} sentences ({test_ratio*100:.0f}%)")
    
    return success


def merge_iob_files(input_files: List[str], output_file: str) -> bool:
    """
    Merge multiple IOB files into one.
    
    Args:
        input_files: List of input file paths
        output_file: Output file path
    
    Returns:
        True if successful, False otherwise
    """
    all_sentences = []
    
    for input_file in input_files:
        sentences = load_iob_file(input_file)
        if sentences:
            all_sentences.extend(sentences)
            print(f"  ✅ Loaded {len(sentences)} sentences from {input_file}")
    
    if all_sentences:
        return save_iob_file(all_sentences, output_file)
    else:
        print(f"❌ No sentences loaded from input files")
        return False


if __name__ == "__main__":
    # Example usage
    import sys
    
    print("Arabic NER Data Utilities")
    print("=" * 50)
    
    if len(sys.argv) > 1:
        file_path = sys.argv[1]
        
        # Validate and analyze
        validate_iob_format(file_path)
        
        sentences = load_iob_file(file_path)
        if sentences:
            stats = get_dataset_statistics(sentences)
            print_statistics(stats)
    else:
        print("\nUsage: python data_utils.py <input_file>")
        print("\nExample:")
        print("  python data_utils.py normalized_full.txt")

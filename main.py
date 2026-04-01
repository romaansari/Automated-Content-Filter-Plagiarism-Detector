import re

# ----------------------------
# Step 1: Read file
# ----------------------------
def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()


# ----------------------------
# Step 2: Remove comments
# ----------------------------
def remove_comments(text):
    # Remove multi-line comments (''' or """)
    text = re.sub(r"'''(.*?)'''", '', text, flags=re.DOTALL)
    text = re.sub(r'"""(.*?)"""', '', text, flags=re.DOTALL)
    
    # Remove single-line comments (# ...)
    text = re.sub(r'#.*', '', text)
    
    return text


# ----------------------------
# Step 3: Normalize whitespace
# ----------------------------
def normalize(text):
    # Remove extra spaces and newlines
    text = re.sub(r'\s+', ' ', text)
    return text.strip().lower()


# ----------------------------
# Step 4: Get meaningful lines
# ----------------------------
def get_lines(text):
    lines = text.split('\n')
    clean_lines = [line.strip() for line in lines if line.strip()]
    return clean_lines


# ----------------------------
# Step 5: Similarity Score
# ----------------------------
def similarity_score(lines1, lines2):
    set1 = set(lines1)
    set2 = set(lines2)
    
    intersection = set1.intersection(set2)
    union = set1.union(set2)
    
    if not union:
        return 0, set()
    
    score = len(intersection) / len(union)
    return score, intersection


# ----------------------------
# MAIN FUNCTION
# ----------------------------
def compare_files(file1, file2):
    text1 = read_file(file1)
    text2 = read_file(file2)

    # Remove comments
    text1 = remove_comments(text1)
    text2 = remove_comments(text2)

    # Get clean lines BEFORE flattening
    lines1 = get_lines(text1)
    lines2 = get_lines(text2)

    # Normalize lines
    lines1 = [normalize(line) for line in lines1]
    lines2 = [normalize(line) for line in lines2]

    # Compare
    score, common = similarity_score(lines1, lines2)

    print(f"\nSimilarity Score: {score * 100:.2f}%\n")

    print("Common Lines:")
    for line in common:
        print(f"- {line}")


# ----------------------------
# RUN
# ----------------------------
if __name__ == "__main__":
    file1 = "file1.py"
    file2 = "file2.py"
    
    compare_files(file1, file2)

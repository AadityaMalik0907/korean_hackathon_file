import math
import re
from collections import Counter
from typing import Dict, List, Tuple, Set

# SKILL_ALIASES mapping as provided
SKILL_ALIASES = {
    # Languages
    "python": "python",
    "pyhton": "python",
    "java": "java",
    "javascript": "javascript",
    "javascrpit": "javascript",
    "js": "javascript",
    "typescript": "typescript",
    "typescrpit": "typescript",
    "c++": "cpp",
    "cpp": "cpp",
    "r": "r",
    "kotlin": "kotlin",
    
    # ML / Data
    "machinelearning": "machine_learning",
    "machine learning": "machine_learning",
    "ml": "machine_learning",
    "sklearn": "machine_learning",
    "deeplearning": "deep_learning",
    "deep learning": "deep_learning",
    "deep-learning": "deep_learning",
    "tensorflow": "tensorflow",
    "pytorch": "pytorch",
    "keras": "keras",
    "nlp": "nlp",
    "bert": "bert",
    "xgboost": "xgboost",
    "feature engineering": "feature_engineering",
    "statistics": "statistics",
    "stats": "statistics",
    "regression": "regression",
    "clustering": "clustering",
    "data-viz": "data_visualization",
    "data visualization": "data_visualization",
    "data viz": "data_visualization",
    "matplotlib": "data_visualization",
    "tableau": "data_visualization",
    "power-bi": "data_visualization",
    "power bi": "data_visualization",
    "powerbi": "data_visualization",
    "pandas": "pandas",
    "numpy": "numpy",
    
    # Web — Frontend
    "react": "react",
    "reacts": "react",
    "reactjs": "react",
    "vue": "vue",
    "vue.js": "vue",
    "vuejs": "vue",
    "redux": "redux",
    "tailwind": "tailwind",
    "html/css": "html_css",
    "html css": "html_css",
    "html": "html_css",
    "css": "html_css",
    "jest": "jest",
    "graphql": "graphql",
    
    # Web — Backend
    "node.js": "nodejs",
    "nodejs": "nodejs",
    "node js": "nodejs",
    "flask": "flask",
    "spring boot": "spring_boot",
    "springboot": "spring_boot",
    "rest api": "rest_api",
    "rest": "rest_api",
    "restapi": "rest_api",
    "microservices": "microservices",
    
    # Databases
    "sql": "sql",
    "mysql": "mysql",
    "mysq": "mysql",
    "postgresql": "postgresql",
    "postgres": "postgresql",
    "mongodb": "mongodb",
    "redis": "redis",
    
    # DevOps / Cloud
    "docker": "docker",
    "kubernetes": "kubernetes",
    "kubernates": "kubernetes",
    "k8s": "kubernetes",
    "ci/cd": "ci_cd",
    "cicd": "ci_cd",
    "ci cd": "ci_cd",
    "aws": "aws",
    
    # Mobile
    "android": "android",
    "firebase": "firebase",
    
    # CS Fundamentals
    "algorithms": "algorithms",
    "algoritms": "algorithms",
    "data structure": "data_structures",
    "data structures": "data_structures",
    "competitive programming": "competitive_programming",
    
    # Design
    "ui/ux": "ui_ux",
    "ui ux": "ui_ux",
    "figma": "figma",
}

# Resume data
RESUMES = {
    "01": {
        "name": "Arjun Sharma",
        "skills": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"
    },
    "02": {
        "name": "Priya Nair",
        "skills": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"
    },
    "03": {
        "name": "Rahul Gupta",
        "skills": "Java, Spring Boot, MySql, Microservices, Docker, kubernates"
    },
    "04": {
        "name": "Sneha Patel",
        "skills": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"
    },
    "05": {
        "name": "Vikram Singh",
        "skills": "C++, Algoritms, Data Structure, competitive programming, python"
    },
    "06": {
        "name": "Ananya Krishnan",
        "skills": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"
    },
    "07": {
        "name": "Karan Mehta",
        "skills": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"
    },
    "08": {
        "name": "Deepika Rao",
        "skills": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"
    },
    "09": {
        "name": "Aditya Kumar",
        "skills": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"
    },
    "10": {
        "name": "Meera Iyer",
        "skills": "python, R, statistics, ML, regression, clustering, Power-BI"
    }
}

# Job descriptions
JOB_DESCRIPTIONS = {
    "JD-1": {
        "company": "Kakao",
        "role": "ML Engineer",
        "skills": "Python, Machine Learning, Deep Learning, TensorFlow, PyTorch, SQL, Data Visualization, NLP, BERT, Feature Engineering, Statistics"
    },
    "JD-2": {
        "company": "Naver",
        "role": "Backend Engineer",
        "skills": "Java, Spring Boot, MySQL, PostgreSQL, Microservices, Docker, Kubernetes, REST API, CI/CD, Redis"
    },
    "JD-3": {
        "company": "Line",
        "role": "Frontend Engineer",
        "skills": "JavaScript, React, Vue, TypeScript, REST API, HTML/CSS, Node.js, GraphQL, Redux, Jest, AWS"
    }
}


def normalize_skills(raw_skills: str) -> List[str]:
    """
    Step 1: Normalize skills
    - Split on commas
    - Lowercase
    - Match multi-word phrases first
    - Apply SKILL_ALIASES
    - Discard unknown tokens
    """
    # Split by comma and strip whitespace
    tokens = [token.strip().lower() for token in raw_skills.split(',')]
    
    normalized = []
    
    for token in tokens:
        # Try to find multi-word phrases first (sort by length descending)
        matched = False
        
        # Check if the token exists in SKILL_ALIASES
        if token in SKILL_ALIASES:
            canonical = SKILL_ALIASES[token]
            normalized.append(canonical)
            matched = True
        
        # If not matched, discard (as per requirements)
    
    return normalized


def deduplicate_skills(skills: List[str]) -> List[str]:
    """
    Step 2: Remove duplicate canonical skills
    """
    # Preserve order while removing duplicates
    seen = set()
    deduplicated = []
    for skill in skills:
        if skill not in seen:
            seen.add(skill)
            deduplicated.append(skill)
    return deduplicated


def build_vocabulary(all_resume_skills: Dict[str, List[str]]) -> List[str]:
    """
    Step 3: Build vocabulary from all normalized, deduplicated resume skills
    Sort alphabetically
    """
    all_skills = set()
    for skills in all_resume_skills.values():
        all_skills.update(skills)
    
    return sorted(all_skills)


def compute_tf_idf(resume_skills: Dict[str, List[str]], vocabulary: List[str]) -> Dict[str, List[float]]:
    """
    Step 4: Compute TF-IDF vectors for resumes
    TF = 1 / N (where N = number of unique skills in resume)
    IDF = ln(10 / df)
    TF-IDF = TF × IDF
    """
    num_resumes = len(resume_skills)
    
    # Calculate document frequency for each skill
    df = {}
    for skill in vocabulary:
        df[skill] = sum(1 for skills in resume_skills.values() if skill in skills)
    
    # Calculate IDF for each skill
    idf = {}
    for skill in vocabulary:
        idf[skill] = math.log(num_resumes / df[skill])
    
    # Calculate TF-IDF vectors
    tfidf_vectors = {}
    for resume_id, skills in resume_skills.items():
        vector = []
        n = len(skills)  # Number of unique skills in resume
        
        for skill in vocabulary:
            if skill in skills:
                tf = 1 / n
                tfidf = tf * idf[skill]
                vector.append(tfidf)
            else:
                vector.append(0.0)
        
        tfidf_vectors[resume_id] = vector
    
    return tfidf_vectors


def build_jd_vector(jd_skills_text: str, vocabulary: List[str]) -> List[int]:
    """
    Step 5: Build binary vector for job description
    """
    # Normalize JD skills
    jd_skills = normalize_skills(jd_skills_text)
    jd_skills = deduplicate_skills(jd_skills)
    
    # Create binary vector
    vector = []
    for skill in vocabulary:
        if skill in jd_skills:
            vector.append(1)
        else:
            vector.append(0)
    
    return vector


def cosine_similarity(vec_a: List[float], vec_b: List[int]) -> float:
    """
    Step 6: Compute cosine similarity
    Cosine(A, B) = (A · B) / (|A| × |B|)
    """
    # Dot product
    dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
    
    # Euclidean norms
    norm_a = math.sqrt(sum(a * a for a in vec_a))
    norm_b = math.sqrt(sum(b * b for b in vec_b))
    
    if norm_a == 0 or norm_b == 0:
        return 0.0
    
    return dot_product / (norm_a * norm_b)


def main():
    """
    Main execution flow
    """
    print("=" * 80)
    print("RESUME MATCHING ENGINE - REDROB AI CAMPUS HACKATHON")
    print("=" * 80)
    print()
    
    # Step 1 & 2: Normalize and deduplicate skills for all resumes
    print("Step 1 & 2: Normalizing and deduplicating resume skills...")
    normalized_resumes = {}
    for resume_id, resume_data in RESUMES.items():
        normalized = normalize_skills(resume_data["skills"])
        deduplicated = deduplicate_skills(normalized)
        normalized_resumes[resume_id] = deduplicated
        print(f"  {resume_data['name']}: {len(deduplicated)} unique skills")
    print()
    
    # Step 3: Build vocabulary
    print("Step 3: Building vocabulary...")
    vocabulary = build_vocabulary(normalized_resumes)
    print(f"  Total vocabulary size: {len(vocabulary)}")
    print(f"  Vocabulary: {vocabulary[:10]}... (showing first 10)")
    print()
    
    # Step 4: Compute TF-IDF vectors
    print("Step 4: Computing TF-IDF vectors for resumes...")
    tfidf_vectors = compute_tf_idf(normalized_resumes, vocabulary)
    print(f"  Computed TF-IDF vectors for {len(tfidf_vectors)} resumes")
    print()
    
    # Step 5 & 6: Process each job description
    print("Step 5 & 6: Matching resumes to job descriptions...")
    print("=" * 80)
    print()
    
    results = {}
    
    for jd_id, jd_data in JOB_DESCRIPTIONS.items():
        print(f"{jd_id} — {jd_data['company']} ({jd_data['role']})")
        
        # Build JD vector
        jd_vector = build_jd_vector(jd_data["skills"], vocabulary)
        
        # Calculate similarity scores for all resumes
        scores = []
        for resume_id, tfidf_vec in tfidf_vectors.items():
            similarity = cosine_similarity(tfidf_vec, jd_vector)
            candidate_name = RESUMES[resume_id]["name"]
            scores.append((candidate_name, similarity))
        
        # Sort by similarity (descending), then by name (ascending) for ties
        scores.sort(key=lambda x: (-x[1], x[0]))
        
        # Get top 3
        top_3 = scores[:3]
        results[jd_id] = top_3
        
        # Format output
        output = ", ".join([f"{name}({score:.2f})" for name, score in top_3])
        print(output)
        print()
    
    print("=" * 80)
    print("FINAL RESULTS")
    print("=" * 80)
    print()
    
    for jd_id, jd_data in JOB_DESCRIPTIONS.items():
        print(f"{jd_id} — {jd_data['company']} ({jd_data['role']})")
        top_3 = results[jd_id]
        output = ", ".join([f"{name}({score:.2f})" for name, score in top_3])
        print(output)
        print()


if __name__ == "__main__":
    main()
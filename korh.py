import math
from typing import List, Dict, Tuple

SKILL_ALIASES = {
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
    "sql": "sql",
    "mysql": "mysql",
    "mysq": "mysql",
    "postgresql": "postgresql",
    "postgres": "postgresql",
    "mongodb": "mongodb",
    "redis": "redis",
    "docker": "docker",
    "kubernetes": "kubernetes",
    "kubernates": "kubernetes",
    "k8s": "kubernetes",
    "ci/cd": "ci_cd",
    "cicd": "ci_cd",
    "ci cd": "ci_cd",
    "aws": "aws",
    "android": "android",
    "firebase": "firebase",
    "algorithms": "algorithms",
    "algoritms": "algorithms",
    "data structure": "data_structures",
    "data structures": "data_structures",
    "competitive programming": "competitive_programming",
    "ui/ux": "ui_ux",
    "ui ux": "ui_ux",
    "figma": "figma",
}

RESUMES = {
    "01": {"name": "Arjun Sharma", "skills": "Pyhton, MachineLearning, SQL, pandas, numpy, Deep-learning"},
    "02": {"name": "Priya Nair", "skills": "JavaScrpit, Reacts, Node.JS, MongoDb, REST api, HTML/CSS"},
    "03": {"name": "Rahul Gupta", "skills": "Java, Spring Boot, MySql, Microservices, Docker, kubernates"},
    "04": {"name": "Sneha Patel", "skills": "Python, TensorFlow, Keras, NLP, BERT, data-viz, matplotlib"},
    "05": {"name": "Vikram Singh", "skills": "C++, Algoritms, Data Structure, competitive programming, python"},
    "06": {"name": "Ananya Krishnan", "skills": "javascript, vue.js, python, flask, PostgreSQL, AWS, CI/CD"},
    "07": {"name": "Karan Mehta", "skills": "Python, Sklearn, XGboost, feature engineering, SQL, tableau"},
    "08": {"name": "Deepika Rao", "skills": "Java, Android, Kotlin, Firebase, REST, UI/UX, figma"},
    "09": {"name": "Aditya Kumar", "skills": "Reactjs, TypeScrpit, GraphQL, redux, tailwind, nodejs, jest"},
    "10": {"name": "Meera Iyer", "skills": "python, R, statistics, ML, regression, clustering, Power-BI"}
}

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


def normalize_skills(text: str, verbose: bool = False) -> List[str]:
    """
    Normalize and deduplicate skills from comma-separated text.
    Handles multi-word phrases correctly.
    """
    # Get multi-word phrases sorted by length (longest first)
    multi_word_phrases = sorted(
        [k for k in SKILL_ALIASES.keys() if ' ' in k],
        key=len,
        reverse=True
    )
    
    tokens = [token.strip().lower() for token in text.split(',')]
    
    normalized = []
    discarded = []
    
    for token in tokens:
        matched = False
        
        # Try multi-word phrases first
        for phrase in multi_word_phrases:
            if token == phrase:
                normalized.append(SKILL_ALIASES[phrase])
                matched = True
                break
        
        # Try single token if no multi-word match
        if not matched and token in SKILL_ALIASES:
            normalized.append(SKILL_ALIASES[token])
            matched = True
        
        if not matched and token:
            discarded.append(token)
    
    # Deduplicate while preserving order
    seen = set()
    result = []
    for skill in normalized:
        if skill not in seen:
            seen.add(skill)
            result.append(skill)
    
    if verbose and discarded:
        print(f"  ⚠ Discarded: {discarded}")
    
    return result


def build_vocabulary(resume_skills: Dict[str, List[str]]) -> List[str]:
    """Build sorted vocabulary from all resume skills."""
    return sorted({
        skill
        for skills in resume_skills.values()
        for skill in skills
    })


def compute_idf(vocabulary: List[str], resume_skills: Dict[str, List[str]]) -> Dict[str, float]:
    """Compute IDF for each skill in vocabulary."""
    num_resumes = len(resume_skills)
    
    df = {
        skill: sum(skill in skills for skills in resume_skills.values())
        for skill in vocabulary
    }
    
    return {
        skill: math.log(num_resumes / df[skill])
        for skill in vocabulary
    }


def compute_tfidf_vector(skills: List[str], vocabulary: List[str], idf: Dict[str, float]) -> List[float]:
    """Compute TF-IDF vector for a list of skills."""
    n = len(skills)
    if n == 0:
        return [0.0] * len(vocabulary)
    
    return [
        (1 / n) * idf[skill] if skill in skills else 0.0
        for skill in vocabulary
    ]


def build_binary_vector(skills: List[str], vocabulary: List[str]) -> List[int]:
    """Build binary vector for job description."""
    skills_set = set(skills)
    return [1 if skill in skills_set else 0 for skill in vocabulary]


def cosine_similarity(vec_a: List[float], vec_b: List[int]) -> float:
    """Compute cosine similarity between two vectors."""
    dot_product = sum(a * b for a, b in zip(vec_a, vec_b))
    
    norm_a = math.sqrt(sum(a * a for a in vec_a))
    norm_b = math.sqrt(sum(b * b for b in vec_b))
    
    if norm_a == 0 or norm_b == 0:
        return 0.0
    
    return dot_product / (norm_a * norm_b)


def match_resumes_to_jd(
    jd_id: str,
    jd_data: Dict,
    resume_vectors: Dict[str, List[float]],
    vocabulary: List[str],
    verbose: bool = False
) -> List[Tuple[str, float]]:
    jd_skills = normalize_skills(jd_data["skills"])
    jd_vector = build_binary_vector(jd_skills, vocabulary)
    
    if verbose:
        print(f"\n{jd_id} — {jd_data['company']} ({jd_data['role']})")
        print(f"JD Skills ({len(jd_skills)}): {jd_skills}")
        print()
    scores = []
    for rid, rvec in resume_vectors.items():
        score = cosine_similarity(rvec, jd_vector)
        name = RESUMES[rid]["name"]
        
        if verbose:
            resume_skills_list = normalize_skills(RESUMES[rid]["skills"])
            matching = set(resume_skills_list) & set(jd_skills)
            print(f"  {name:20s} | Score: {score:.4f} | Matches: {len(matching)}/{len(jd_skills)} | {sorted(matching)}")
        scores.append((name, round(score, 2)))
    scores.sort(key=lambda x: (-x[1], x[0]))
    
    return scores


def main(verbose: bool = True):
    """Main execution with optional verbose output."""
    
    if verbose:
        print("=" * 80)
        print("RESUME MATCHING ENGINE")
        print("=" * 80)
        print("\nSTEP 1-2: Normalizing & Deduplicating Skills")
        print("-" * 80)
    
    # Normalize all resume skills
    resume_skills = {}
    for rid, data in RESUMES.items():
        if verbose:
            print(f"{rid}. {data['name']:20s} | Raw: {data['skills'][:50]}...")
        
        skills = normalize_skills(data["skills"], verbose=verbose)
        resume_skills[rid] = skills
        
        if verbose:
            print(f"    Normalized ({len(skills)}): {skills}")
    
    # Build vocabulary
    vocabulary = build_vocabulary(resume_skills)
    
    if verbose:
        print(f"\nSTEP 3: Building Vocabulary")
        print("-" * 80)
        print(f"Vocabulary Size: {len(vocabulary)}")
        print(f"Skills: {vocabulary}")
    
    # Compute IDF
    idf = compute_idf(vocabulary, resume_skills)
    
    if verbose:
        print(f"\nSTEP 4: Computing TF-IDF Vectors")
        print("-" * 80)
        print(f"Sample IDF values:")
        for skill in list(vocabulary)[:5]:
            print(f"  {skill}: {idf[skill]:.4f}")
    
    # Build TF-IDF vectors for all resumes
    resume_vectors = {
        rid: compute_tfidf_vector(skills, vocabulary, idf)
        for rid, skills in resume_skills.items()
    }
    
    if verbose:
        print(f"\nSTEP 5-6: Matching Resumes to Job Descriptions")
        print("=" * 80)
    
    # Match each JD
    all_results = {}
    for jd_id, jd_data in JOB_DESCRIPTIONS.items():
        scores = match_resumes_to_jd(jd_id, jd_data, resume_vectors, vocabulary, verbose)
        all_results[jd_id] = scores[:3]
    
    # Print final results
    print("\n" + "=" * 80)
    print("FINAL RESULTS FOR SUBMISSION")
    print("=" * 80)
    print()
    
    for jd_id, jd_data in JOB_DESCRIPTIONS.items():
        top3 = all_results[jd_id]
        print(f"{jd_id} — {jd_data['company']} ({jd_data['role']})")
        print(", ".join(f"{name}({score:.2f})" for name, score in top3))
        print()


if __name__ == "__main__":
    main(verbose=True)
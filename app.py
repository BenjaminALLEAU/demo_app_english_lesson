import streamlit as st
import random
import time
import json
from pathlib import Path

# Configuration de la page
st.set_page_config(
    page_title="English Training Platform",
    page_icon="🎯",
    layout="centered"
)

# ==================== CHARGEMENT DE LA BASE DE DONNÉES ====================

@st.cache_data
def load_exercises_database():
    """Charge la base de données d'exercices depuis le fichier JSON"""
    json_path = Path(__file__).parent / "exercises_database.json"
    with open(json_path, 'r', encoding='utf-8') as f:
        return json.load(f)

# Charger la base de données
EXERCISES_DB = load_exercises_database()

# ==================== CONFIGURATION ====================

TIMEOUT_SECONDS = 10

# ==================== SESSION STATE ====================

if 'page' not in st.session_state:
    st.session_state.page = 'menu'
if 'exercise_type' not in st.session_state:
    st.session_state.exercise_type = None
if 'exercise_category' not in st.session_state:
    st.session_state.exercise_category = None
if 'selected_items' not in st.session_state:
    st.session_state.selected_items = []
if 'current_index' not in st.session_state:
    st.session_state.current_index = 0
if 'user_answers' not in st.session_state:
    st.session_state.user_answers = []
if 'question_start_time' not in st.session_state:
    st.session_state.question_start_time = None

# ==================== FONCTIONS UTILITAIRES ====================

def reset_exercise(exercise_type, category_key, count=10):
    """Réinitialise un exercice"""
    db = EXERCISES_DB[exercise_type]
    
    if exercise_type == "sharp_smart":
        count = 5  # Sharp'n'Smart a toujours 5 questions
    
    st.session_state.exercise_type = exercise_type
    st.session_state.exercise_category = category_key
    st.session_state.selected_items = random.sample(
        db[category_key]["items"], 
        min(count, len(db[category_key]["items"]))
    )
    st.session_state.current_index = 0
    st.session_state.user_answers = []
    st.session_state.question_start_time = time.time()
    st.session_state.page = 'exercise'

def submit_answer(answer, timeout=False):
    """Enregistre la réponse et passe à la question suivante"""
    current_item = st.session_state.selected_items[st.session_state.current_index]
    
    # Déterminer la bonne réponse selon le type d'exercice
    if st.session_state.exercise_type == "automatization":
        correct_answer = current_item["end"]
        question = current_item["start"]
    elif st.session_state.exercise_type == "vocabulary":
        correct_answer = current_item["french"]
        question = current_item["english"]
    elif st.session_state.exercise_type == "sharp_smart":
        correct_answer = current_item["answer"]
        question = current_item["instruction"]
    
    st.session_state.user_answers.append({
        'number': st.session_state.current_index + 1,
        'question': question,
        'expected': correct_answer,
        'user_answer': answer,
        'timeout': timeout
    })
    
    st.session_state.current_index += 1
    st.session_state.question_start_time = time.time()
    
    # Si tous les items sont complétés, aller à la page des résultats
    if st.session_state.current_index >= len(st.session_state.selected_items):
        st.session_state.page = 'results'

# ==================== PAGES ====================

def show_menu():
    """Affiche le menu principal"""
    st.title("🎓 English Training Platform")
    st.markdown("---")
    
    st.markdown("### Choose your exercise type:")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("🔄 AUTOMATIZATION\n\nGrammar Transformations", 
                     use_container_width=True, type="primary", key="menu_auto"):
            st.session_state.page = 'select_automatization'
            st.rerun()
    
    with col2:
        if st.button("📚 VOCABULARY\n\nEnglish → French", 
                     use_container_width=True, type="primary", key="menu_vocab"):
            st.session_state.page = 'select_vocabulary'
            st.rerun()
    
    with col3:
        if st.button("⚡ SHARP'N'SMART\n\nRapid Transformations", 
                     use_container_width=True, type="primary", key="menu_sharp"):
            st.session_state.page = 'select_sharp_smart'
            st.rerun()
    
    # Instructions
    st.markdown("---")
    st.markdown("### 📋 How it works")
    st.info("""
    **AUTOMATIZATION**: Transform verb tenses (10 questions, 10 sec each)
    
    **VOCABULARY**: Translate English words to French (10 words, 10 sec each)
    
    **SHARP'N'SMART**: Quick sentence transformations (5 phrases, 10 sec each)
    """)

def show_select_category(exercise_type):
    """Affiche la sélection de catégorie pour un type d'exercice"""
    icons = {
        "automatization": "🔄",
        "vocabulary": "📚",
        "sharp_smart": "⚡"
    }
    titles = {
        "automatization": "Select Transformation Type",
        "vocabulary": "Select Vocabulary Category",
        "sharp_smart": "Select Transformation Type"
    }
    
    st.title(f"{icons[exercise_type]} {titles[exercise_type]}")
    st.markdown("---")
    
    db = EXERCISES_DB[exercise_type]
    
    # Grouper par niveau
    levels = {"beginner": "🟢 Beginner Level", 
              "intermediate": "🟡 Intermediate Level", 
              "advanced": "🔴 Advanced Level"}
    
    for level_key, level_name in levels.items():
        categories = {k: v for k, v in db.items() if v.get("level") == level_key}
        
        if categories:
            st.markdown(f"### {level_name}")
            for key, value in categories.items():
                icon = "📝" if exercise_type == "automatization" else "📖" if exercise_type == "vocabulary" else "⚡"
                if st.button(f"{icon} {value['name']}", key=f"{exercise_type}_{key}", use_container_width=True):
                    count = 5 if exercise_type == "sharp_smart" else 10
                    reset_exercise(exercise_type, key, count)
                    st.rerun()
    
    st.markdown("---")
    if st.button("⬅️ Back to Menu", use_container_width=True):
        st.session_state.page = 'menu'
        st.rerun()

def show_exercise():
    """Affiche l'exercice en cours"""
    icons = {
        "automatization": "🔄",
        "vocabulary": "📚",
        "sharp_smart": "⚡"
    }
    titles = {
        "automatization": "Automatization Exercise",
        "vocabulary": "Vocabulary Exercise",
        "sharp_smart": "Sharp'n'Smart Exercise"
    }
    
    exercise_type = st.session_state.exercise_type
    db = EXERCISES_DB[exercise_type]
    category_name = db[st.session_state.exercise_category]["name"]
    
    st.title(f"{icons[exercise_type]} {titles[exercise_type]}")
    st.markdown(f"**Category:** {category_name}")
    
    # Initialiser le timer
    if st.session_state.question_start_time is None:
        st.session_state.question_start_time = time.time()
    
    # Calculer le temps écoulé
    elapsed_time = time.time() - st.session_state.question_start_time
    remaining_time = max(0, TIMEOUT_SECONDS - elapsed_time)
    
    # Vérifier si le temps est écoulé
    if remaining_time <= 0:
        submit_answer("", timeout=True)
        st.rerun()
    
    # Barre de progression
    total_questions = len(st.session_state.selected_items)
    progress = st.session_state.current_index / total_questions
    st.progress(progress)
    st.markdown(f"**Question {st.session_state.current_index + 1}/{total_questions}**")
    
    # Timer visuel
    if remaining_time > 6:
        timer_color = "🟢"
    elif remaining_time > 3:
        timer_color = "🟡"
    else:
        timer_color = "🔴"
    st.markdown(f"### {timer_color} Time remaining: {remaining_time:.1f}s")
    
    st.markdown("---")
    
    # Afficher la question actuelle
    current_item = st.session_state.selected_items[st.session_state.current_index]
    
    if exercise_type == "automatization":
        st.markdown(f"### 📢 Transform:")
        st.markdown(f"# {current_item['start']}")
    elif exercise_type == "vocabulary":
        st.markdown(f"### 📢 Translate to French:")
        st.markdown(f"# {current_item['english']}")
    elif exercise_type == "sharp_smart":
        st.markdown(f"### 📢 Instruction:")
        st.markdown(f"# {current_item['instruction']}")
    
    # Formulaire pour la réponse
    with st.form(key=f"answer_form_{st.session_state.current_index}", clear_on_submit=True):
        user_answer = st.text_input(
            "Your answer:",
            key=f"input_{st.session_state.current_index}",
            placeholder="Type your answer and press Enter...",
            label_visibility="collapsed"
        )
        
        col1, col2 = st.columns([3, 1])
        with col1:
            submit_button = st.form_submit_button("✅ Submit", use_container_width=True, type="primary")
        with col2:
            if st.form_submit_button("🚪 Quit", use_container_width=True):
                st.session_state.page = 'menu'
                st.rerun()
        
        if submit_button:
            if user_answer.strip():
                submit_answer(user_answer.strip(), timeout=False)
                st.rerun()
            else:
                st.warning("Please enter an answer before submitting!")
    
    # Auto-refresh pour mettre à jour le timer
    time.sleep(0.1)
    st.rerun()

def show_results():
    """Affiche les résultats de l'exercice"""
    icons = {
        "automatization": "🔄",
        "vocabulary": "📚",
        "sharp_smart": "⚡"
    }
    titles = {
        "automatization": "Automatization Results",
        "vocabulary": "Vocabulary Results",
        "sharp_smart": "Sharp'n'Smart Results"
    }
    
    exercise_type = st.session_state.exercise_type
    st.title(f"{icons[exercise_type]} {titles[exercise_type]}")
    st.markdown("---")
    
    # Calculer le score
    total = len(st.session_state.user_answers)
    correct_count = sum(
        1 for answer in st.session_state.user_answers
        if answer['user_answer'].lower().strip() == answer['expected'].lower().strip()
    )
    
    # Afficher le score
    score_percentage = (correct_count / total) * 100
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Questions", total)
    with col2:
        st.metric("Correct Answers", correct_count)
    with col3:
        st.metric("Score", f"{score_percentage:.0f}%")
    
    # Feedback selon le score
    st.markdown("---")
    if correct_count >= total * 0.9:
        st.success("🏆 Excellent! You have mastered it perfectly!")
    elif correct_count >= total * 0.7:
        st.success("👍 Very good! A few small errors to correct.")
    elif correct_count >= total * 0.5:
        st.warning("💪 Not bad! Keep practicing.")
    else:
        st.error("📚 You need more practice. Keep working on it!")
    
    # Détails des réponses
    st.markdown("---")
    st.markdown("### 📋 Detailed Correction")
    
    for answer in st.session_state.user_answers:
        is_correct = (answer['user_answer'].lower().strip() == 
                     answer['expected'].lower().strip())
        
        if is_correct:
            with st.expander(f"✅ Question {answer['number']}: {answer['question']}", expanded=False):
                st.markdown(f"**Your answer:** {answer['user_answer']}")
                st.markdown(f"**Correct answer:** {answer['expected']}")
                st.success("Correct!")
        else:
            with st.expander(f"❌ Question {answer['number']}: {answer['question']}", expanded=True):
                st.markdown(f"**Your answer:** '{answer['user_answer']}'")
                st.markdown(f"**Correct answer:** '{answer['expected']}'")
                if answer['timeout']:
                    st.error("⏰ Time's up! (No answer)")
                else:
                    st.error("Incorrect")
    
    # Boutons d'action
    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔄 Try Again", use_container_width=True, type="primary"):
            count = 5 if exercise_type == "sharp_smart" else 10
            reset_exercise(exercise_type, st.session_state.exercise_category, count)
            st.rerun()
    with col2:
        if st.button("🏠 Back to Menu", use_container_width=True):
            st.session_state.page = 'menu'
            st.rerun()

# ==================== NAVIGATION ====================

def main():
    # CSS personnalisé
    st.markdown("""
    <style>
    .stButton>button {
        height: 60px;
        font-size: 18px;
    }
    input[type="text"] {
        font-size: 20px !important;
        padding: 15px !important;
    }
    </style>
    """, unsafe_allow_html=True)
    
    # Router les pages
    if st.session_state.page == 'menu':
        show_menu()
    elif st.session_state.page == 'select_automatization':
        show_select_category('automatization')
    elif st.session_state.page == 'select_vocabulary':
        show_select_category('vocabulary')
    elif st.session_state.page == 'select_sharp_smart':
        show_select_category('sharp_smart')
    elif st.session_state.page == 'exercise':
        show_exercise()
    elif st.session_state.page == 'results':
        show_results()

if __name__ == "__main__":
    main()
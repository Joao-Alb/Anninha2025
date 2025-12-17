import streamlit as st
import time
import base64
import os

class ProbabilityGame():
    def __init__(self, data):
        self.data = data
        # Persist question index and UI state in Streamlit session_state
        if 'question_index' not in st.session_state:
            st.session_state['question_index'] = len(data.get('questions', [])) - 1
        if 'answered' not in st.session_state:
            st.session_state['answered'] = False
        if 'last_vote' not in st.session_state:
            st.session_state['last_vote'] = None
        if 'last_correct' not in st.session_state:
            st.session_state['last_correct'] = None

    def get_image_base64(self, path):
        if path.startswith(('http://', 'https://')):
            return path
        
        if not os.path.exists(path):
            return ""
            
        with open(path, "rb") as image_file:
            encoded_string = base64.b64encode(image_file.read()).decode()
        
        # Guess mime type based on extension
        if path.lower().endswith('.png'):
            mime = 'image/png'
        elif path.lower().endswith('.jpg') or path.lower().endswith('.jpeg'):
            mime = 'image/jpeg'
        elif path.lower().endswith('.gif'):
            mime = 'image/gif'
        else:
            mime = 'image/png' # Default
            
        return f"data:{mime};base64,{encoded_string}"

    def load_css(self):
        st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Quicksand:wght@400;600;700&display=swap');

        /* Main Background - Dark Cute Theme */
        .stApp {
            background-color: #2B2B3B; /* Dark Slate */
            font-family: 'Quicksand', sans-serif;
        }

        /* Title Styling */
        h1 {
            color: #FFB6C1; /* Light Pink */
            font-family: 'Quicksand', sans-serif;
            font-weight: 700;
            text-align: center;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.5);
        }

        /* Card Container */
        .game-card {
            background-color: #3E3E50; /* Lighter Dark */
            padding: 2rem;
            border-radius: 20px;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.3);
            text-align: center;
            margin-top: 2rem;
            margin-bottom: 2rem;
            border: 2px solid #FF69B4; /* Hot Pink Border */
        }
        
        /* Centered Image */
        .game-image {
            display: block;
            margin-left: auto;
            margin-right: auto;
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            margin-bottom: 1.5rem;
            box-shadow: 0 4px 8px rgba(0,0,0,0.2);
        }

        /* Question Text */
        .question-text {
            font-size: 1.5rem;
            color: #FFF0F5; /* Lavender Blush */
            margin-bottom: 1rem;
            font-weight: 600;
        }

        /* Custom Button Styling */
        div.stButton > button {
            width: 100%;
            border-radius: 15px;
            height: 3em;
            background-color: #FF69B4; /* Hot Pink */
            color: white;
            font-weight: bold;
            font-size: 18px;
            border: none;
            transition: all 0.3s ease;
            box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        }

        div.stButton > button:hover {
            background-color: #FF1493; /* Deep Pink */
            transform: translateY(-2px);
            box-shadow: 0 6px 8px rgba(0,0,0,0.4);
        }

        div.stButton > button:active {
            transform: translateY(0);
        }

        /* Feedback Text */
        .feedback-correct {
            color: #98FB98; /* Pale Green */
            font-size: 1.5rem;
            font-weight: bold;
            animation: fadeIn 0.5s;
        }
        .feedback-wrong {
            color: #FF6347; /* Tomato */
            font-size: 1.5rem;
            font-weight: bold;
            animation: fadeIn 0.5s;
        }

        @keyframes fadeIn {
            from { opacity: 0; transform: translateY(10px); }
            to { opacity: 1; transform: translateY(0); }
        }
        </style>
        """, unsafe_allow_html=True)

    def run(self):
        self.load_css()
        
        # Header
        st.markdown("<h1>💖 Quem é mais provável? 💖</h1>", unsafe_allow_html=True)
        
        q_idx = st.session_state.get('question_index', -1)
        
        # Main Game Container
        with st.container():
            if q_idx >= 0:
                question = self.data.get('questions')[q_idx]['question']
                self.ask_question(question, q_idx)
            else:
                self.show_completion_screen()

    def ask_question(self, question, idx):
        # Determine which image to show
        image_path = self.data.get('image')
        
        # If answered correctly and a specific image exists for it, use it
        if st.session_state.get('answered') and st.session_state.get('last_correct'):
            if self.data.get('correct_image'):
                image_path = self.data.get('correct_image')

        # Prepare image HTML if exists
        img_html = ""
        if image_path:
            img_src = self.get_image_base64(image_path)
            if img_src:
                img_html = f'<img src="{img_src}" class="game-image" width="150">'
        
        # Single Markdown block for the card content
        st.markdown(f"""
        <div class="game-card">
            {img_html}
            <p class="question-text">{question}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Buttons are outside the card div, but styled to look related
        self.options(idx)

    def options(self, idx):
        # If already answered, show the result and continue button
        if st.session_state.get('answered', False):
            self.show_feedback()
            st.markdown("---")
            col_center = st.columns([1, 2, 1])
            with col_center[1]:
                st.button("✨ Próxima Pergunta ✨", key=f"continue_{idx}", on_click=self.next_question)
        else:
            # Voting buttons
            col1, col2 = st.columns(2)
            with col1:
                st.button("👦 João", key=f"João_{idx}", on_click=lambda opt="joao", i=idx: self.vote(opt, i))
            with col2:
                st.button("👧 Anninha", key=f"Anninha_{idx}", on_click=lambda opt="anna", i=idx: self.vote(opt, i))

    def vote(self, option, idx):
        correct = self.data.get('questions')[idx]['answer']
        is_correct = bool(option.lower() == correct.lower())
        
        st.session_state['answered'] = True
        st.session_state['last_vote'] = option
        st.session_state['last_correct'] = is_correct
        
        if is_correct:
            st.balloons()

    def show_feedback(self):
        is_correct = st.session_state.get('last_correct')
        if is_correct:
            st.markdown('<p class="feedback-correct">🎉 Você acertou! Mandou bem gata! 🎉</p>', unsafe_allow_html=True)
        else:
            st.markdown('<p class="feedback-wrong">😅 Ops! Não foi dessa vez...</p>', unsafe_allow_html=True)

    def next_question(self):
        st.session_state['question_index'] = st.session_state.get('question_index', -1) - 1
        st.session_state['answered'] = False
        st.session_state['last_vote'] = None
        st.session_state['last_correct'] = None

    def show_completion_screen(self):
        st.markdown("""
        <div class="game-card">
            <h2 style="color: #DB7093;">Fim de Jogo! 💑</h2>
            <p class="question-text">Obrigado por jogar, meu amor!</p>
            <p style="font-size: 3rem;">❤️</p>
        </div>
        """, unsafe_allow_html=True)
        st.balloons()

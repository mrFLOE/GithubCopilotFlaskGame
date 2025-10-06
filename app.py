from flask import Flask, render_template, request, redirect, url_for, session
import random

app = Flask(__name__)
app.secret_key = 'your_secret_key'

# Predefined word lists for games
memory_words = ['apple', 'banana', 'cherry', 'grape', 'orange']
scramble_words = ['python', 'flask', 'arcade', 'session', 'template']

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/rps', methods=['GET', 'POST'])
def rock_paper_scissors():
    if 'rps_score' not in session:
        session['rps_score'] = {'wins': 0, 'losses': 0, 'draws': 0}

    result = None
    if request.method == 'POST':
        user_choice = request.form['choice']
        computer_choice = random.choice(['Rock', 'Paper', 'Scissors'])
        
        if user_choice == computer_choice:
            result = 'Draw'
            session['rps_score']['draws'] += 1
        elif (user_choice == 'Rock' and computer_choice == 'Scissors') or \
             (user_choice == 'Paper' and computer_choice == 'Rock') or \
             (user_choice == 'Scissors' and computer_choice == 'Paper'):
            result = 'You Win'
            session['rps_score']['wins'] += 1
        else:
            result = 'You Lose'
            session['rps_score']['losses'] += 1

        session.modified = True

    return render_template('rps.html', result=result, score=session['rps_score'])

@app.route('/memory', methods=['GET', 'POST'])
def memory_challenge():
    if 'memory_score' not in session:
        session['memory_score'] = {'correct_attempts': 0, 'total_attempts': 0}

    word = None
    result = None
    if request.method == 'POST':
        user_input = request.form['word']
        word = session.pop('memory_word', None)
        if word and user_input.lower() == word.lower():
            result = 'Correct!'
            session['memory_score']['correct_attempts'] += 1
        else:
            result = f'Wrong, the word was {word}'
        session['memory_score']['total_attempts'] += 1
        session.modified = True
    else:
        word = random.choice(memory_words)
        session['memory_word'] = word

    return render_template('memory.html', word=word, result=result, score=session['memory_score'])

@app.route('/scramble', methods=['GET', 'POST'])
def word_scramble():
    if 'scramble_score' not in session:
        session['scramble_score'] = {'correct': 0, 'total': 0}

    scrambled = None
    result = None
    if request.method == 'POST':
        user_input = request.form['guess']
        original_word = session.pop('scramble_word', None)
        if original_word and user_input.lower() == original_word.lower():
            result = 'You got it!'
            session['scramble_score']['correct'] += 1
        else:
            result = f'Try again. The word was {original_word}'
        session['scramble_score']['total'] += 1
        session.modified = True
    else:
        original_word = random.choice(scramble_words)
        scrambled = ''.join(random.sample(original_word, len(original_word)))
        session['scramble_word'] = original_word

    return render_template('scramble.html', scrambled=scrambled, result=result, score=session['scramble_score'])

if __name__ == '__main__':
    app.run(debug=True)
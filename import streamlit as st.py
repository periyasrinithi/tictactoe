import streamlit as st

# --- Helper Functions ---
def check_winner(board):
    # Rows, columns, and diagonals
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] != '':
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] != '':
            return board[0][i]
    if board[0][0] == board[1][1] == board[2][2] != '':
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] != '':
        return board[0][2]
    return None

def board_full(board):
    return all(cell != '' for row in board for cell in row)

# --- Title and Instructions ---
st.set_page_config(page_title="Tic Tac Toe", layout="centered")
st.title("🎲 Financial Tic-Tac-Toe Game")

st.write("""
Two players take turns to place X or O.
Each move is a financial decision!
""")

# --- Initialize Game State ---
if 'board' not in st.session_state:
    st.session_state.board = [['' for _ in range(3)] for _ in range(3)]
    st.session_state.turn = 'X'
    st.session_state.game_over = False
    st.session_state.winner = None

board = st.session_state.board
turn = st.session_state.turn

# --- Display Board ---
for i in range(3):
    cols = st.columns(3)
    for j in range(3):
        cell_label = board[i][j] if board[i][j] != '' else ' '
        if not st.session_state.game_over and board[i][j] == '':
            if cols[j].button(" ", key=f"{i}-{j}", help=f"Place {turn} here"):
                board[i][j] = turn
                winner = check_winner(board)

                if winner:
                    st.session_state.winner = winner
                    st.session_state.game_over = True
                elif board_full(board):
                    st.session_state.game_over = True
                    st.session_state.winner = 'Draw'
                else:
                    st.session_state.turn = 'O' if turn == 'X' else 'X'
        else:
            cols[j].markdown(f"### {cell_label}")

# --- Game Status ---
if st.session_state.game_over:
    if st.session_state.winner == 'Draw':
        st.warning("It's a draw!")
    else:
        st.success(f"🎉 Player {st.session_state.winner} wins!")
else:
    st.info(f"🧠 Player {st.session_state.turn}'s turn")

# --- Restart Button ---
if st.button("🔁 Restart Game"):
    st.session_state.board = [['' for _ in range(3)] for _ in range(3)]
    st.session_state.turn = 'X'
    st.session_state.game_over = False
    st.session_state.winner = None
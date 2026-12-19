import sys 
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from game import START, LEVEL_1, roll, on_board, is_win, Move
from solver import bfs
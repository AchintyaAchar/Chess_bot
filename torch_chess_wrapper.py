import torch
import torch.nn as nn
import numpy as np
import chess as ch
import os 
import time as t

def stopwatch(func):
    def wrapper(*args , **kwargs):
        start = t.time()
        result = func(*args, **kwargs)
        dur = t.time()-start
        print(f'function {func.__name__} executed in {dur*1000:.6f} milliseconds')
        return result
    return wrapper


class torch_chess_sim:
    def __init__(self, chess_board=None):
        if chess_board != None:
            self.board_state = chess_board
        else:
            self.board_state = ch.Board()

        pieces = ['q', 'B', 'p', 'r', 'R', 'Q', 'P', 'b', 'K', 'n', 'N', 'k', -1]
        self.chesspiece_token_id_dict = {piece:t_id for piece, t_id in zip(pieces, range(len(pieces)))}

    def to_torch(self, board):
        piece_map = board.piece_map()

        np_board = np.full((8,8), -1, dtype=object)

        for square, piece in piece_map.items():
            rank, file = divmod(square, 8)
            np_board[rank, file] = piece.symbol()

        np_board = np.array([self.chesspiece_token_id_dict[piece] for piece in np_board.flat]).reshape(8,8)
    
        return torch.tensor((np_board))
    
    def give_possible_tensor_moves(self, board):
        possible_board_states = []
        
        for move in board.legal_moves:
            board.push(move)
            possible_board_states.append(self.to_torch(board))
            board.pop()

        batch = torch.stack(possible_board_states)
        return batch

    def accept_bot_move(self, batch_idx, board):
        return board.legal_moves[batch_idx]
       
            



if __name__ == '__main__':

    obj = torch_chess_sim()
    print(obj.to_torch(obj.board_state))
    print(len(obj.give_possible_tensor_moves(obj.board_state)))


        

        






   


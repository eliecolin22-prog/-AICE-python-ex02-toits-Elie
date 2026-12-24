def solution(board):
    n=len(board)
    m=len(board[0])
    au_soleil=0
    for i in range(n):
        for j in range(m):
            if board[i][j]!=0:          
                cpt=0                   
                for k in range(j):      # bâtiments à gauche
                    if board[i][k] - board[i][j] > j - k:  # si différence > distance : cpt augmente de 1
                        cpt += 1
                if cpt==0:              
                    au_soleil+=1
    return au_soleil
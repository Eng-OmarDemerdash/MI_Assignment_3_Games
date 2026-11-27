"""Implement generic search using the game interface in Instructions.md."""

import math


def minimax(game, state, evaluate, depth, max_player=0):
    """Return (value, action) at a fixed depth from max_player's perspective."""
    # Ask the game whose turn it is. Check terminal utility before the cutoff.
    raise NotImplementedError("Implement depth-limited minimax.")


def alphabeta(
    game,
    state,
    evaluate,
    depth,
    max_player=0,
    *,
    alpha=-math.inf,
    beta=math.inf,
    ordered=False,
):
    """
    - Return (value, action);
    - use order_moves when ordered and more than one move remains.
    """
    # A pruned child's returned bound need not equal its exact minimax value.

    # Check for a terminal state first
    game_terminated, score_tuple = game.is_terminal(state)
    if game_terminated:
        # score of max player index
        return (score_tuple[max_player], None)

    # At depth zero on a nonterminal state, return evaluate(game, state, max_player) and None.
    if depth == 0:
        return (evaluate(game, state, max_player), None)

    # Use it at MAX and MIN nodes when ordered=True and more than one
    # play remains. On the final ply, ordering is optional.

    player_turn = game.get_turn(state)

    iteration_list = None
    if ordered and depth > 1:
        iteration_list = order_moves(game, state, evaluate, max_player)
    else:
        iteration_list = game.get_actions(state)

    # max value func
    if max_player == player_turn:
        return max_value(
            game,
            iteration_list,
            state,
            evaluate,
            depth,
            max_player,
            alpha,
            beta,
            ordered,
        )

    # min value func
    else:
        return min_value(
            game,
            iteration_list,
            state,
            evaluate,
            depth,
            max_player,
            alpha,
            beta,
            ordered,
        )


def min_value(
    game, iteration_list, state, evaluate, depth, max_player, alpha, beta, ordered
):
    v = math.inf
    best_action = None
    for action in iteration_list:
        next_state = game.get_successor(state, action)
        child_value, _ = alphabeta(
            game,
            next_state,
            evaluate,
            depth - 1,
            max_player,
            alpha=alpha,
            beta=beta,
            ordered=ordered,
        )
        # MIN NODE: if child value is less than this action is better
        if child_value < v:
            best_action = action

        v = min(v, child_value)
        if v <= alpha:
            return (v, best_action)
        beta = min(beta, v)
    return (v, best_action)


def max_value(
    game, iteration_list, state, evaluate, depth, max_player, alpha, beta, ordered
):
    v = -math.inf
    best_action = None
    for action in iteration_list:
        next_state = game.get_successor(state, action)
        child_value, _ = alphabeta(
            game,
            next_state,
            evaluate,
            depth - 1,
            max_player,
            alpha=alpha,
            beta=beta,
            ordered=ordered,
        )
        # MAX NODE: if child value is bigger then this action is better
        if child_value > v:
            best_action = action
        v = max(v, child_value)
        if v >= beta:
            return (v, best_action)
        alpha = max(alpha, v)
    return (v, best_action)


def order_moves(game, state, evaluate, max_player=0):
    """Return a list or tuple of legal actions by successor score, with stable ties."""
    # Score terminal successors by utility. At a MIN node, lower scores go first.
    score_list = list()
    for action in game.get_actions(state):
        next_state = game.get_successor(state, action)

        # Check for a terminal state first
        game_terminated, score_tuple = game.is_terminal(next_state)
        if game_terminated:
            # score of max player index
            score_list.append((score_tuple[max_player], action))
        else:
            score_list.append((evaluate(game, next_state, max_player), action))

    player_turn = game.get_turn(state)

    # max player turn
    if max_player == player_turn:
        ordered_list = sorted(score_list, reverse=True, key=lambda x: x[0])
        return [x[1] for x in ordered_list]
    else:
        ordered_list = sorted(score_list, key=lambda x: x[0])
        return [x[1] for x in ordered_list]


def expectimax(game, state, evaluate, depth, max_player=0):
    """Return (value, action) for a MAX decision and uniformly random opposition."""
    # Unit tests call this function on tree fixtures. A chance root has no action.
    raise NotImplementedError("Implement standalone expectimax.")


def solve_chomp_endgame(game, state, max_player=0):
    """Optional bonus. Return the exact Chomp utility and an optimal move."""
    raise NotImplementedError("The optional Chomp endgame solver was not implemented.")

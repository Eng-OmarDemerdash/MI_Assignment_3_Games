"""Score nonterminal positions from a fixed MAX perspective."""


def evaluate_connect_four(game, state, max_player):
    """Use Connect Four features to return a finite score between -1000 and 1000."""
    # state.board contains six rows of seven cells (None, 0 or 1).
    # Each line in game.lines is a tuple of four (row, column) coordinates.
    raise NotImplementedError("Implement the Connect Four evaluator.")


def evaluate_chomp(game, state, max_player):
    """Use the bar shape and side to move to score Chomp."""
    # state.board holds one remaining length per row (three or four rows).
    # Each action is a (row, column) pair. game.get_turn(state) identifies who moves next.
    # is a row of squares

    # drop zero rows
    shape = tuple(x for x in state.board if x != 0)

    # straight line check (row)
    if len(shape) == 1:
        player_turn = game.get_turn(state)
        # case (1, )
        if shape[0] == 1:
            if player_turn == max_player:
                return -963
            else:
                return 963
        else:
            # strict between -1000 and 1000
            if player_turn == max_player:
                return 963
            else:
                return -963

    # straight line check (column)
    if len(shape) >= 2:
        valid = True
        for x in shape:
            if x != 1:
                valid = False
                break

        if valid:
            # if its the AI (MAX score) he wins
            # if the player (MIN Score) he wins
            player_turn = game.get_turn(state)
            # strict between -1000 and 1000
            if player_turn == max_player:
                return 963
            else:
                return -963

    # check the L shape
    if shape[0] > 1:
        equals_one = True
        for i, x in enumerate(shape):
            if i == 0:
                continue
            if x != 1:
                equals_one = False
        if equals_one:
            # rows and columns are the same
            if shape[0] == len(shape):
                # if its the AI (MAX score) he wins
                # if the player (MIN Score) he wins
                player_turn = game.get_turn(state)
                # strict between -1000 and 1000

                # here if the ai starts he will definietly lose
                if player_turn == max_player:
                    return -963
                # here if the player starts he will definietly lose
                else:
                    return 963
            # rows and column are not the same
            # there is a chance for the second to win
            else:
                player_turn = game.get_turn(state)
                # strict between -1000 and 1000
                if player_turn == max_player:
                    return 963
                else:
                    return -963

    for action in game.get_actions(state):
        next_state = game.get_successor(state, action)
        game_terminated, _ = game.is_terminal(next_state)
        # ignore the state that makes the game ends and player takes poison
        if game_terminated:
            continue

        next_shape = tuple(x for x in next_state.board if x != 0)
        # check the L shape
        if next_shape[0] > 1:
            equals_one = True
            for i, x in enumerate(next_shape):
                if i == 0:
                    continue
                if x != 1:
                    equals_one = False
            if equals_one:
                # rows and columns are the same
                if next_shape[0] == len(next_shape):
                    # if its the AI (MAX score) he wins
                    # if the player (MIN Score) he wins
                    player_turn = game.get_turn(state)
                    # strict between -1000 and 1000

                    # here if the ai starts he will definietly lose
                    if player_turn == max_player:
                        return 800
                    # here if the player starts he will definietly lose
                    else:
                        return -800
    return 0

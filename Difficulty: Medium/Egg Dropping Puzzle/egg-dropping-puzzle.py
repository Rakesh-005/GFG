
class Solution:
    def eggDrop(self, n, k):

        # n = Number of available eggs
        # k = Number of floors in the building

        # ------------------------------------------------
        # STEP 1: Create the DP array
        # ------------------------------------------------

        # dp[e] represents the maximum number of floors
        # that we can determine with the CURRENT number
        # of moves and e eggs.
        #
        # Initially, we have made 0 moves.
        # With 0 moves, we cannot determine any floors.
        dp = [0] * (n + 1)

        # Count the number of moves we have performed.
        moves = 0

        # ------------------------------------------------
        # STEP 2: Keep making moves until we can cover
        # all k floors.
        # ------------------------------------------------

        while dp[n] < k:

            # We are going to perform one more move.
            moves += 1

            # Update the DP array from right to left.
            #
            # IMPORTANT:
            # We move backwards so that dp[e - 1] still
            # contains the result from the PREVIOUS move.
            for e in range(n, 0, -1):

                # If the egg breaks:
                # We have e - 1 eggs and moves - 1 moves.
                #
                # If the egg survives:
                # We still have e eggs and moves - 1 moves.
                #
                # The current floor itself contributes 1.
                #
                # Therefore:
                # New coverage =
                # Previous coverage with e eggs
                # + Previous coverage with e-1 eggs
                # + Current floor.

                dp[e] = dp[e] + dp[e - 1] + 1

                # We only need to cover k floors.
                # Capping avoids unnecessarily large values.
                dp[e] = min(dp[e], k)

        # The first time dp[n] reaches k gives
        # the minimum number of moves required.
        return moves

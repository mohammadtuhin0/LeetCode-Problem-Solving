
class Solution:
    def flipLights(self, n, presses):

        n = min(n, 3)

        initial = (1 << n) - 1

        states = {initial}

        buttons = []

        # Button 1: All bulbs
        buttons.append((1 << n) - 1)

        # Button 2: Even positions
        mask = 0
        for i in range(n):
            if (i + 1) % 2 == 0:
                mask |= (1 << i)
        buttons.append(mask)

        # Button 3: Odd positions
        mask = 0
        for i in range(n):
            if (i + 1) % 2 == 1:
                mask |= (1 << i)
        buttons.append(mask)

        # Button 4: Positions 1, 4, 7, ...
        mask = 0
        for i in range(n):
            if i % 3 == 0:
                mask |= (1 << i)
        buttons.append(mask)

        for _ in range(presses):

            new_states = set()

            for state in states:

                for button in buttons:

                    new_state = state ^ button

                    new_states.add(new_state)

            states = new_states

        return len(states)

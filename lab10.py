# Problem-solving practice 2 (competition / LeetCode style) - a step up in difficulty.
#
# Most of these are natural fits for a STACK or a QUEUE (this week's data structures).
#
# For EACH problem, work out your problem-solving OUTLINE first - restate the problem,
# try a small example by hand, and sketch your approach - BEFORE you write or generate
# any code. You may use an AI assistant to help implement your plan (see the README),
# but do the thinking first.
#
# Do not rename the functions - the tests use these names.


def eval_rpn(tokens):
    # Outline (write your plan here first):
    # need to solve postfix math from a list of strings and return an int
    # example: ["2", "1", "+", "3", "*"] -> push 2, push 1, see +, pop 1 and 2, push 3, push 3, see *, pop 3 and 3, push 9
    # plan: use a stack. push numbers as ints. when i hit an operator, pop the top 2 numbers
    # (second one popped goes first for - and /), do the math, push result back. use int(a / b) so division rounds toward 0 
    stack = []
    operators = {"+", "-", "*", "/"}

    for token in tokens:
        if token in operators:
            b = stack.pop()
            a = stack.pop()
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            elif token == "/":
                stack.append(int(a / b))
        else:
            stack.append(int(token))

    return stack[0]


def decode_string(s):
    # Outline:
    # 
    # expand strings like k[encoded], can have brackets inside brackets
    # example: "3[a2[c]]" -> save ("", 3) at first [, save ("a", 2) at second [, at first ] make "acc", at second ] repeat 3x -> "accaccacc"
    # plan: use a stack to save the current string and number whenever i see '[' then reset them.
    # when i hit ']', pop the old string and count, multiply current string by count, and attach to old string
    stack = []
    current_str = ""
    current_num = 0

    for ch in s:
        if ch.isdigit():
            current_num = current_num * 10 + int(ch)
        elif ch == "[":
            stack.append((current_str, current_num))
            current_str = ""
            current_num = 0
        elif ch == "]":
            prev_str, num = stack.pop()
            current_str = prev_str + (current_str * num)
        else:
            current_str += ch

    return current_str


def daily_temperatures(temps):
    # Outline:
    # find how many days until a warmer temp for each day in the list, 0 if never warmer
    # example: [73, 74, 75, 71, 69, 72, 76, 73] -> 73 waits 1 day for 74, 75 waits 4 days for 76
    # plan: keep a stack of day indices still waiting for a warmer temp.
    # loop through temps; if today is warmer than the day on top of the stack, pop it and save (today - prev_day)
    result = [0] * len(temps)
    waiting_stack = []

    for i, temp in enumerate(temps):
        while waiting_stack and temp > temps[waiting_stack[-1]]:
            prev_day = waiting_stack.pop()
            result[prev_day] = i - prev_day
        waiting_stack.append(i)

    return result


def num_islands(grid):   # Part 4 - stretch (optional)
    # Outline:
    # count separate groups of "1"s connected up/down/left/right in the grid
    # example: ["11000", "11000", "00100", "00011"] -> top left group, middle 1, bottom right pair = 3 islands
    # plan: loop through every cell. when i find an unvisited "1", add 1 to count and use a queue (bfs)
    # to check all connected "1"s around it and mark them visited so i don't count them twice
    if not grid:
        return 0

    rows = len(grid)
    cols = len(grid[0])
    visited = set()
    islands = 0

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                islands += 1
                to_visit = [(r, c)]
                visited.add((r, c))

                while to_visit:
                    curr_r, curr_c = to_visit.pop()
                    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                        nr, nc = curr_r + dr, curr_c + dc
                        if (
                            0 <= nr < rows
                            and 0 <= nc < cols
                            and grid[nr][nc] == "1"
                            and (nr, nc) not in visited
                        ):
                            visited.add((nr, nc))
                            to_visit.append((nr, nc))

    return islands


def main():
    # Optional scratch space - try your functions here, then run: python lab10.py
    # print(eval_rpn(["2", "1", "+", "3", "*"]))   # 9
    pass
    print(eval_rpn(["2", "1", "+", "3", "*"]))
    print(decode_string("3[a2[c]]"))
    print(daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]))
    print(num_islands(["11000", "11000", "00100", "00011"]))

if __name__ == "__main__":
    main()

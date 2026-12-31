def answer(n, x, l):
    maxanswer = 0

    def solve(index, count, total):
        nonlocal maxanswer

        if total > x or count > n:
            return

        maxanswer = max(maxanswer, total)

        if index == len(l):
            return
        print(count,index)
        # Take current element
        solve(index + 1, count + 1, total + l[index])
        
        # Don't take current element
        solve(index + 1, count, total)

    solve(0, 0, 0)
    return maxanswer


print(answer(3, 45, [10,42,4,0,2]))
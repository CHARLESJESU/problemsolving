def wordBreak(s: str, wordDict: list[str]) -> bool:
    reach=[False]*(len(s)+1)
    reach[0]=True
    for end in range(len(s)+1):
        for start in range(end):
            if reach[start] and s[start:end] in wordDict:
                reach[end]=True
                break
    print(reach)
    return reach[len(s)]


print(wordBreak("catsand",["cats","dog","sand","and","cat"]))
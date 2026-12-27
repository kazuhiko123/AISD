def word_break(s, words):
    words = set(words)

    dp = [False] * (len(s) + 1)
    dp[0] = True

    for i in range(1, len(s) + 1):
        for j in range(max(0, i - 20), i):

            if dp[j] and s[j:i] in words:
                dp[i] = True
                break

    return dp[-1]


print(word_break("leetcode", ["leet", "code"]))

print(word_break("applepenapple", ["apple", "pen"]))

print(word_break(
    "catsandog",
    ["cats", "dog", "sand", "and", "cat"]
))
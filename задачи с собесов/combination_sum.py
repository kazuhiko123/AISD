def combination_sum(candidates, target):
    nums = sorted(candidates)
    result = []

    def find(start, remaining, path):

        if remaining == 0:
            result.append(path.copy())
            return

        for i in range(start, len(nums)):

            if nums[i] > remaining:
                break

            path.append(nums[i])

            find(i, remaining - nums[i], path)

            path.pop()

    find(0, target, [])

    return result


print(combination_sum([2, 3, 6, 7], 7))
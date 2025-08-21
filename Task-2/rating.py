def candies(rating):
    n = 3
    candy = [1, 1, 1]

    if rating[1] > rating[0]:
        candy[1] = candy[0] + 1
    if rating[2] > rating[1]:
        candy[2] = candy[1] + 1

    if rating[1] > rating[2]:
        candy[1] = max(candy[1], candy[2] + 1)
    if rating[0] > rating[1]:
        candy[0] = max(candy[0], candy[1] + 1)

    return sum(candy)  

print(candies([1, 0, 2]))
# Program to calculate Mean, Median and Mode

import statistics

numbers = [10, 20, 20, 30, 40, 50, 20]

mean = statistics.mean(numbers)
median = statistics.median(numbers)
mode = statistics.mode(numbers)

print("Numbers:", numbers)
print("Mean:", mean)
print("Median:", median)
print("Mode:", mode)

"""QUESTION NO.9
Given a sample mean of 105, a population mean of 100, a standard deviation of 15, and a sample size of 25, calculate the z-score and p-value. Based on a significance level of 0.05, do you reject or fail to reject the null hypothesis?
Task: Write Python code to calculate the z-score and p-value for the given data.
Objective: Apply the formula for the z-score and interpret the p-value for hypothesis testing.
Answer
Given data: sample mean = 105, population mean = 100, population standard deviation = 15, sample size = 25.

Step 1: Calculate the z-score using the formula:
Z = (sample mean - population mean) / (population standard deviation / square root of sample size)
So,
Z = (105 - 100) / (15 / sqrt(25)) = 5 / (15/5) = 5 / 3 = 1.67

Step 2: Calculate the p-value (two-tailed). For Z = 1.67, the p-value is approximately 0.095.

Step 3: Compare p-value with significance level 0.05.
Since p = 0.095 is greater than 0.05, we fail to reject the null hypothesis.

Conclusion: There is not enough statistical evidence at the 5 percent significance level to conclude that the sample mean is significantly different from the population mean."""
from scipy.stats import norm
import numpy as np

x_bar = 105
mu = 100
sigma = 15
n = 25

z = (x_bar - mu) / (sigma / np.sqrt(n))
p_value = 2 * (1 - norm.cdf(abs(z)))

print("Z-score:", round(z, 2))
print("p-value:", round(p_value, 4))
# -----------------------------------------
"""
Question 10: 
Simulate a binomial distribution with 10 trials and a probability of success of 0.6 using Python. Generate 1,000 samples and plot the distribution. What is the expected mean and variance?
Task: Use Python to generate the data, plot the distribution, and calculate the mean and variance.
Objective: Understand the properties of a binomial distribution and verify them through simulation.

Answer:
Given parameters: number of trials = 10, probability of success = 0.6, sample size = 1000.

Theoretical mean:
mean = n * p = 10 * 0.6 = 6

Theoretical variance:
variance = n * p * (1 - p) = 10 * 0.6 * 0.4 = 2.4

So expected mean = 6 and expected variance = 2.4.
"""
import numpy as np
import matplotlib.pyplot as plt

n = 10
p = 0.6
samples = 1000

data = np.random.binomial(n, p, samples)

plt.hist(data, bins=range(0, 12), edgecolor='black')
plt.title("Binomial Distribution (n=10, p=0.6)")
plt.xlabel("Number of Successes")
plt.ylabel("Frequency")
plt.show()

print("Sample Mean:", np.mean(data))
print("Sample Variance:", np.var(data))

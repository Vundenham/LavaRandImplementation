from scipy.stats import chisquare

filename = 'numData.txt'

def read_numbers_from_file(filename):
    with open(filename, 'r') as file:
        numbers = [int(line.strip()) for line in file if line.strip().isdigit()]
    return numbers

counts = read_numbers_from_file(filename)

n_categories = len(counts)
total = sum(counts)
expected = [total/n_categories] * n_categories

chi2_stat, p_value = chisquare(
  f_obs=counts,        # Observed frequencies
  f_exp=expected,      # Expected frequencies
  ddof=0               # Degrees of freedom adjustment
)

# Print results
print(f"Chi-square statistic: {chi2_stat}")
print(f"P-value: {p_value}")

# Interpret results
alpha = 0.05
if p_value < alpha:
  print("Reject the null hypothesis: The proportions are significantly different.")
else:
  print("Fail to reject the null hypothesis: The proportions are not significantly different.")
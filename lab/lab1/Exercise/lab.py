# lab.py


from pathlib import Path
import io
import pandas as pd
import numpy as np


# ---------------------------------------------------------------------
# QUESTION 0
# ---------------------------------------------------------------------


def consecutive_ints(ints):
    return any(ints[i] + 1 == ints[i + 1] or ints[i] - 1 == ints[i + 1] for i in range(0, len(ints) - 1))


# ---------------------------------------------------------------------
# QUESTION 1
# ---------------------------------------------------------------------


def median_vs_mean(nums):
    median = nums[int((len(nums) - 1) / 2)] if len(nums) % 2 == 1 else (nums[int(len(nums) / 2 - 1)] + nums[int(len(nums) / 2)]) / 2
    mean = sum(nums) / len(nums)
    return median <= mean


# ---------------------------------------------------------------------
# QUESTION 2
# ---------------------------------------------------------------------


def same_diff_ints(ints):
    for j in range(1, len(ints)):
        if any(ints[i] + j == ints[i + j] or ints[i] - j == ints[i + j] for i in range(0, len(ints) - j)):
            return True
    return False

# ---------------------------------------------------------------------
# QUESTION 3
# ---------------------------------------------------------------------


def n_prefixes(s, n):
    ans = ''
    while (n > 0):
        ans += s[0:n]
        n -= 1
    return ans


# ---------------------------------------------------------------------
# QUESTION 4
# ---------------------------------------------------------------------

def exploded_numbers(ints, n):
    ans = []
    pad_to = len(str(max(ints) + n))
    pad = lambda x: (pad_to - len(str(x))) * '0' + str(x)
    for i in ints:
        s = ''
        for j in range(0, 2 * n + 1):
            s += pad(i + j - n)
            if j < 2 * n:
                s += ' '
        ans.append(s)
    return ans


# ---------------------------------------------------------------------
# QUESTION 5
# ---------------------------------------------------------------------


def add_root(A):
    array_helper = np.arange(len(A))
    return A + array_helper ** 0.5

def where_square(A):
    return ~(A ** 0.5 - (A ** 0.5).astype(int)).astype(bool)
    


# ---------------------------------------------------------------------
# QUESTION 6
# ---------------------------------------------------------------------


def growth_rates(A):
    array_helper = np.hstack((A[1:], A[-1]))
    return np.round((array_helper - A) / A * 100, 2)
    
    
def with_leftover(A):
    leftover = 20 % A
    leftover = np.cumsum(leftover)
    return -1 if np.where(leftover > A)[0].shape[0] == 0 else np.where(leftover > A)[0][0]


# ---------------------------------------------------------------------
# QUESTION 7
# ---------------------------------------------------------------------

def cut_name(name):
    if name.endswith('Jr.') or name.endswith('III'):
        name = name[:-3]
    return name.split(' ')[-1]

def salary_stats(salary):
    ans = {}
    ans['num_players'] = salary.shape[0]
    ans['num_teams'] = salary.groupby('Team').count().shape[0]
    ans['total_salary'] = salary['Salary'].sum()
    ans['highest_salary'] = salary.at[salary['Salary'].idxmax(),'Player'] 
    ans['avg_los'] = round(salary[salary['Team'] == 'Los Angeles Lakers']['Salary'].mean(), 2)
    fifth_lowest = salary.sort_values(by = 'Salary').iloc[4]
    ans['fifth_lowest'] = fifth_lowest['Player'] + ', ' + fifth_lowest['Team']
    ans['duplicates'] = any(salary.loc[:, 'Player'].apply(cut_name).duplicated())
    ans['total_highest'] = salary[salary['Team'] == salary.at[salary['Salary'].idxmax(),'Team']]['Salary'].sum()
    return pd.Series(ans)




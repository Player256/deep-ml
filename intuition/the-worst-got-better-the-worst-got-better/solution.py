import numpy as np
def expected_retest(first, second, score):
    # first: each student's score on test 1 (a list)
    # second: the same students' scores on test 2, in the same order (a list)
    # score: a test-1 score, e.g. 55
    # return the expected test-2 score of a student who scored that on test 1, e.g. 61.0
    first = np.array(first)
    second = np.array(second)
    
    mean1, std1 = np.mean(first), np.std(first)
    mean2, std2 = np.mean(second), np.std(second)

    corr = np.corrcoef(first, second)[0, 1]
    z1 = (score - mean1)/std1
    expected = mean2 + corr * z1 * std2
    return expected

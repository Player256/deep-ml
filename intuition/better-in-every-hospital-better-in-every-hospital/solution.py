def treatment_effect(hospitals):
    # hospitals: one row per hospital, [treated_recovered, treated_total, untreated_recovered, untreated_total] (a list of lists)
    # return how much the treatment changes the recovery rate, e.g. 0.1 for 10 points better, -0.1 for worse
    
    total_patients = 0
    weighted_effect = 0

    for tr, tt, ur, ut in hospitals:
        treated_rate = tr / tt
        untreated_rate = ur / ut

        hospital_effect = treated_rate - untreated_rate

        hospital_size = tt + ut

        weighted_effect += hospital_effect * hospital_size
        total_patients += hospital_size

    return weighted_effect / total_patients

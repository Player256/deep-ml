def chance_sick(base_rate, catch_rate, false_alarm_rate):
    # base_rate: share of people who have the disease
    # catch_rate: chance a sick person tests positive
    # false_alarm_rate: chance a healthy person tests positive
    # someone tested positive: return the chance they are sick
    sick_pos = base_rate * catch_rate
    healthy_pos = (1 - base_rate) * false_alarm_rate

    return sick_pos / (sick_pos + healthy_pos)


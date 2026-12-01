burglary = 0.001
earthquake = 0.01
alarm_given_both = 0.95

joint_prob_both = burglary * earthquake * alarm_given_both

print("Burglary =", burglary)
print("Earthquake =", earthquake)
print("Alarm given both =", alarm_given_both)
print("Joint probability of both =", joint_prob_both)
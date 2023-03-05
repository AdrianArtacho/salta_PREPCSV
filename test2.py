## Statistical analysis on every audio feature
feature_id = 0  # where to start
total_features = 68
indep_features = round(total_features/2)
print(indep_features)
while (feature_id < total_features):
    feature_nr = round(feature_id % indep_features) + 1
    if feature_id <= indep_features:
        feature_letter = "f"
    else:
        feature_letter = "d"

    print(feature_id, feature_nr, feature_letter)

    feature_id = feature_id + 1

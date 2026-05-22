import os
import cv2

# Digital que será analisada
sample = cv2.imread(
    "SOCOFing/Altered/Altered-Hard/150__M_Right_index_finger_Obl.BMP"
)

best_score = 0
filename = None
image = None
kp1, kp2, mp = None, None, None

# Percorre a base
for file in os.listdir("SOCOFing/Real")[:1000]:

    fingerprint_image = cv2.imread(
        "SOCOFing/Real/" + file
    )

    sift = cv2.SIFT_create()

    # Extrai características
    keypoints_1, descriptors_1 = sift.detectAndCompute(sample, None)
    keypoints_2, descriptors_2 = sift.detectAndCompute(
        fingerprint_image,
        None
    )

    # Matcher
    matches = cv2.FlannBasedMatcher(
        {'algorithm': 1, 'trees': 10},
        {}
    ).knnMatch(descriptors_1, descriptors_2, k=2)

    match_points = []

    # Filtra matches bons
    for p, q in matches:
        if p.distance < 0.1 * q.distance:
            match_points.append(p)

    keypoints = min(
        len(keypoints_1),
        len(keypoints_2)
    )

    # Score
    if len(match_points) / keypoints * 100 > best_score:

        best_score = len(match_points) / keypoints * 100

        filename = file
        image = fingerprint_image
        kp1, kp2, mp = (
            keypoints_1,
            keypoints_2,
            match_points
        )

# Resultado
print("BEST MATCH:", filename)
print("SCORE:", best_score)

# Desenha correspondências
result = cv2.drawMatches(
    sample,
    kp1,
    image,
    kp2,
    mp,
    None
)

result = cv2.resize(
    result,
    None,
    fx=4,
    fy=4
)

cv2.imshow("Resultado", result)

cv2.waitKey(0)
cv2.destroyAllWindows()
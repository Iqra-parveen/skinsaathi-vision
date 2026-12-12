"""Care tips shown to the user. Guidance only, never a diagnosis."""

SKIN_TIPS = {
    "dry": "Use a mild hydrating cleanser, a rich moisturiser, and sunscreen every day.",
    "normal": "Use a gentle cleanser, a light moisturiser, and sunscreen every day.",
    "oily": "Use a gentle foaming cleanser, an oil-free moisturiser, and sunscreen every day.",
}

ACNE_TIPS = {
    "acne": ("Wash your face gently twice a day, do not pick or squeeze spots, "
             "and choose products labelled non-comedogenic. If the acne is painful, "
             "severe or keeps coming back, see a dermatologist."),
    "clear": "No visible acne was found. Keep your routine simple.",
}

UNSURE_TIP = "The model is not sure. Try again in daylight, facing the camera, with no filter."

DISCLAIMER = ("Guidance only, not a medical diagnosis. "
              "For persistent or severe skin problems, see a dermatologist.")
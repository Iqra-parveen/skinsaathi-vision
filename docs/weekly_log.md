# Weekly Log (SOP Appendix B)

## Week 11
- Done: downloaded skin type dataset (Apache 2.0), found 447 duplicate copies and 13 label-conflict groups, clean 70/15/15 split, two baselines, MobileNetV2 frozen and fine-tuned (val macro-F1 0.704)
- Problems: frozen model weaker than SVM; overfitting (train 91%, val 72%)
- Next: acne dataset, acne model, final test run

## Week 12
- Done: baselines on test set, acne dataset (ACNE04 from Hugging Face), removed 38 duplicate acne images, built acne vs clear split
- Problems: acne and clear photos come from different sources (source-only test 0.894)
- Next: final test run

## Week 13
- Done: acne model (frozen then fine-tuned), final test run, Grad-CAM, confusion matrices
- Results: skin type test macro-F1 0.659 (target 0.70 not met), acne test F1 0.993 (with source caveat)
- Next: quality check, predict.py, tests, Gradio app
## Week 14
## Week 14
- Done: quality check, predict function, 12 tests passing, Streamlit app deployed on Streamlit Community Cloud (Hugging Face Gradio Spaces became paid)
- Problems: HF needed a paid plan; repo made public for deployment; OpenCV 5 broke the face detector (pinned 4.11)
- Next: real photo checks, response time, usability test, report
## Week 15


# Solar Cell Maintenance Triage – Project Report

## 1. Objective
Develop an experimental CNN-based system to classify
solar cell electroluminescence images using ELPV labels.

## 2. Dataset
- Total images: 2,624
- Image dimensions: 300 x 300
- Grayscale images
- Four defect-probability annotation values:
  0.0, 0.333, 0.667, 1.0
- Cell types: Mono and Poly

## 3. Preprocessing
- Pixel normalization to [0, 1]
- Added channel dimension
- Stratified train, validation and test split
- Training: 1,679 images
- Validation: 420 images
- Testing: 525 images

## 4. Model Development
Two CNN models were experimented with:
- Original CNN
- Improved CNN with augmentation and
  Global Average Pooling

## 5. Original CNN Results
- Test accuracy: 68.76%
- Test loss: 1.2904
- Macro F1-score: 0.39

## 6. Improved CNN Results
- Test accuracy: 30.86%
- Test loss: 1.2382
- Macro F1-score: 0.30

## 7. Final Model Selection
The original CNN was selected because it achieved
higher test accuracy and macro F1-score.

## 8. Limitations
- Minority classes have poor classification performance.
- The dataset is imbalanced.
- Results are experimental and require further validation.
- ELPV annotations are not measured power-loss values.
- This prototype should not be used as an autonomous
  maintenance or safety decision system.

## 9. Dataset License
ELPV dataset: CC BY-NC-SA 4.0.
Credit the original ELPV dataset authors.

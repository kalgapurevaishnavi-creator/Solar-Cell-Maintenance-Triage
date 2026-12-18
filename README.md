
# Solar Cell Maintenance Triage

## Project Overview
An AI-based computer vision project using the ELPV dataset
to classify solar cell electroluminescence images into
four defect-probability categories.

## Dataset
- Dataset: ELPV
- Total images: 2,624
- Image size: 300 x 300
- Image type: Grayscale
- Classes: 0.0, 0.333, 0.667, 1.0
- Cell types: Mono and Poly

## Model
- CNN with 4-class Softmax output
- TensorFlow / Keras
- Class-weighted training

## Results
- Test accuracy: 68.76%
- Macro F1-score: 0.39

Performance is uneven across classes, especially for
the minority classes. This is an experimental prototype,
not a validated solar-cell maintenance decision system.

## Project Structure
- models/
- dataset/
- notebooks/
- results/
- reports/
- app/

## License
ELPV dataset: CC BY-NC-SA 4.0.
Refer to the original dataset authors and licence
before redistributing dataset content.

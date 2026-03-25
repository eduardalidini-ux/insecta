# PRD: Albanian Dragonfly Classifier App
## 1. Product Vision & Objective
To create a real-time mobile application that allows users to identify dragonfly species native to Albania by simply pointing their smartphone camera at the insect. The app will serve as a digital field guide, promoting biodiversity awareness and citizen science.

## 2. Target Audience
Nature enthusiasts and hobbyist entomologists.

Students and biology researchers in Albania.

Tourists and hikers exploring Albanian nature.

## 3. Core Features (MVP - Minimum Viable Product)
Live Camera Feed: A full-screen or prominent camera view acting as the primary user interface.

Real-Time Object Detection (Bounding Box): The app must detect the presence of a dragonfly in the frame and draw a bounding box around it in real time.

Real-Time Classification: Once a dragonfly is detected within the box, the app must classify the specific species and display its scientific (Latin) name directly underneath or near the bounding box.

Performance: The inference (detection and classification) must happen fast enough to feel "real-time" to the user (ideally >15 frames per second) without requiring an internet connection.

## 4. Technical Stack
Mobile Framework: Flutter (Dart) for building a cross-platform (iOS & Android) mobile application.

Machine Learning (Training & Inference): TensorFlow.

Note on architecture: While TensorFlow.js is excellent for web browsers, for a native Flutter mobile app running offline, we will actually use the trained model in TensorFlow Lite (TFLite). It is the industry standard for running real-time, low-latency models directly on mobile devices.

Dataset: 1,651 occurrences included in download. 1,057 images sourced from GBIF, filtered for Albanian dragonfly species.

## 5. Data & Machine Learning Constraints
Dataset Scope & Imbalance: The target taxonomy consists of exactly 55 species spread across 10 families. While there are ~1,057 total images available, the data is heavily imbalanced. The most abundant species (Calopteryx virgo) dominates the dataset, whereas approximately 40% of the species have fewer than 10 recorded occurrences, meaning some classes will only have a handful of images to learn from.

The Core ML Challenge: Deep learning models typically require hundreds of images per class to learn distinguishing features (like wing venation, thorax patterns, or color). Training a model from scratch on 55 classes with such a skewed, low-volume dataset will lead to poor accuracy and "overfitting" (where the model just memorizes the training images rather than learning what the dragonfly actually looks like).

The ML Solution (Concepts to Implement): * Transfer Learning: We will utilize a pre-trained Object Detection model (e.g., MobileNetV2-SSD or YOLO) that has already been trained on millions of generic images. We will freeze its foundational layers (which detect edges, shapes, and colors) and only retrain the final layers on our 55 dragonfly classes.

Heavy Data Augmentation: To compensate for the rare species (those with <5 images), we will programmatically generate variations of the existing photos by applying random horizontal flips, slight rotations, brightness shifts, and zooming.

Hierarchical Classification (Fallback): If the model struggles to differentiate between highly similar species within the same genus (due to lack of data), the app will be designed to confidently predict the Family (e.g., Libellulidae) or Genus (e.g., Sympetrum) instead of forcing an incorrect exact species guess.



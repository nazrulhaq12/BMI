from pptx import Presentation

# Create a presentation object
prs = Presentation()

# Slide 1: Title Slide
slide_1 = prs.slides.add_slide(prs.slide_layouts[0])
title_1 = slide_1.shapes.title
subtitle_1 = slide_1.placeholders[1]
title_1.text = "BMI Prediction Using Deep Learning and Face Detection"
subtitle_1.text = "Overview and Implementation"

# Slide 2: Introduction to BMI Prediction
slide_2 = prs.slides.add_slide(prs.slide_layouts[1])
title_2 = slide_2.shapes.title
content_2 = slide_2.shapes.placeholders[1].text_frame
title_2.text = "Introduction to BMI Prediction"
content_2.text = "BMI (Body Mass Index) is a measure of body fat based on height and weight. Using face detection and deep learning models, we can estimate BMI from images."

# Slide 3: System Overview and Workflow
slide_3 = prs.slides.add_slide(prs.slide_layouts[1])
title_3 = slide_3.shapes.title
content_3 = slide_3.shapes.placeholders[1].text_frame
title_3.text = "System Overview and Workflow"
content_3.text = "1. Image Upload\n2. Face Detection using Haar Cascade\n3. Image Preprocessing\n4. BMI Prediction using Deep Learning Model\n5. Display Results"

# Slide 4: Face Detection using Haar Cascade
slide_4 = prs.slides.add_slide(prs.slide_layouts[1])
title_4 = slide_4.shapes.title
content_4 = slide_4.shapes.placeholders[1].text_frame
title_4.text = "Face Detection using Haar Cascade"
content_4.text = "Haar Cascade is an object detection algorithm used to identify faces in images. OpenCV provides pre-trained models to detect faces in grayscale images."

# Slide 5: Deep Learning Model for BMI Prediction
slide_5 = prs.slides.add_slide(prs.slide_layouts[1])
title_5 = slide_5.shapes.title
content_5 = slide_5.shapes.placeholders[1].text_frame
title_5.text = "Deep Learning Model for BMI Prediction"
content_5.text = "We use a deep learning model built on top of ResNet50 architecture for BMI prediction. The model is trained on images to estimate BMI values based on facial features."

# Slide 6: Pre-trained Age Model (ResNet50)
slide_6 = prs.slides.add_slide(prs.slide_layouts[1])
title_6 = slide_6.shapes.title
content_6 = slide_6.shapes.placeholders[1].text_frame
title_6.text = "Pre-trained Age Model (ResNet50)"
content_6.text = "We use ResNet50 pre-trained on ImageNet as the base model for feature extraction. The age model is customized with a final dense layer for BMI prediction."

# Slide 7: BMI Prediction Mechanism
slide_7 = prs.slides.add_slide(prs.slide_layouts[1])
title_7 = slide_7.shapes.title
content_7 = slide_7.shapes.placeholders[1].text_frame
title_7.text = "BMI Prediction Mechanism"
content_7.text = "1. Detect faces in the input image.\n2. Preprocess the detected face (resize to 224x224).\n3. Use the deep learning model to predict BMI.\n4. Scale the result to a realistic BMI range."

# Slide 8: Model Integration in GUI (Tkinter)
slide_8 = prs.slides.add_slide(prs.slide_layouts[1])
title_8 = slide_8.shapes.title
content_8 = slide_8.shapes.placeholders[1].text_frame
title_8.text = "Model Integration in GUI (Tkinter)"
content_8.text = "The Tkinter GUI allows users to upload images, trigger BMI predictions, and view the results interactively. The interface integrates the face detection and prediction model."

# Slide 9: Example and Test Results
slide_9 = prs.slides.add_slide(prs.slide_layouts[1])
title_9 = slide_9.shapes.title
content_9 = slide_9.shapes.placeholders[1].text_frame
title_9.text = "Example and Test Results"
content_9.text = "Example: After uploading a face image, the system detected the face and predicted the BMI as 22.3.\nTest Results: The model achieves good accuracy on real-world images."

# Slide 10: Challenges and Considerations
slide_10 = prs.slides.add_slide(prs.slide_layouts[1])
title_10 = slide_10.shapes.title
content_10 = slide_10.shapes.placeholders[1].text_frame
title_10.text = "Challenges and Considerations"
content_10.text = "1. Face detection accuracy depends on image quality.\n2. Prediction accuracy can vary based on facial features.\n3. Dataset diversity is crucial for model generalization."

# Slide 11: Conclusion and Future Work
slide_11 = prs.slides.add_slide(prs.slide_layouts[1])
title_11 = slide_11.shapes.title
content_11 = slide_11.shapes.placeholders[1].text_frame
title_11.text = "Conclusion and Future Work"
content_11.text = "This project demonstrates how deep learning can estimate BMI from face images. Future work involves improving model accuracy, expanding the dataset, and exploring additional health metrics."

# Save the presentation
pptx_file = "/mnt/data/BMIPrediction_Presentation.pptx"
prs.save(pptx_file)

pptx_file  # Return the path to the saved PowerPoint file

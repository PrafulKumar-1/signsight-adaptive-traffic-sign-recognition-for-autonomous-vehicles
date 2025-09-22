import cv2
import numpy as np
import tensorflow as tf
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelBinarizer
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Conv2D, MaxPooling2D, Flatten, Dense, Dropout
import matplotlib.pyplot as plt

# 1. Data Generation (Synthetic Traffic Signs)
def generate_synthetic_data(num_samples=100, img_size=32):
    images = []
    labels = []
    num_classes = 3  # Example: Stop, Yield, Speed Limit

    for i in range(num_samples):
        # Create a simple synthetic image (e.g., colored square)
        img = np.zeros((img_size, img_size, 3), dtype=np.uint8)
        color = (np.random.randint(0, 255), np.random.randint(0, 255), np.random.randint(0, 255))
        x1 = np.random.randint(0, img_size // 2)
        y1 = np.random.randint(0, img_size // 2)
        x2 = np.random.randint(img_size // 2, img_size)
        y2 = np.random.randint(img_size // 2, img_size)
        cv2.rectangle(img, (x1, y1), (x2, y2), color, -1)

        images.append(img)
        labels.append(np.random.randint(0, num_classes))  # Assign a random label

    return np.array(images), np.array(labels)

images, labels = generate_synthetic_data()

# 2. Preprocessing
img_size = 32
images = np.array([cv2.resize(img, (img_size, img_size)) for img in images])
images = images.astype('float32') / 255.0

# Convert labels to one-hot encoding
encoder = LabelBinarizer()
labels = encoder.fit_transform(labels)

# Split data
X_train, X_test, y_train, y_test = train_test_split(images, labels, test_size=0.2, random_state=42)

# 3. Model Building
model = Sequential([
    Conv2D(32, (3, 3), activation='relu', input_shape=(img_size, img_size, 3)),
    MaxPooling2D((2, 2)),
    Conv2D(64, (3, 3), activation='relu'),
    MaxPooling2D((2, 2)),
    Flatten(),
    Dense(128, activation='relu'),
    Dropout(0.5),
    Dense(labels.shape[1], activation='softmax')  # Output layer with softmax
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# 4. Model Training
epochs = 10
batch_size = 32
history = model.fit(X_train, y_train, epochs=epochs, batch_size=batch_size, validation_data=(X_test, y_test))

# 5. Evaluation
loss, accuracy = model.evaluate(X_test, y_test, verbose=0)
print(f"Test Accuracy: {accuracy}")

# 6. Visualization (Training History)
plt.plot(history.history['accuracy'], label='accuracy')
plt.plot(history.history['val_accuracy'], label = 'val_accuracy')
plt.xlabel('Epoch')
plt.ylabel('Accuracy')
plt.ylim([0, 1])
plt.legend(loc='lower right')
plt.show()

# 7. Example Prediction (Optional)
# Assuming you have a new image 'new_image'
# new_image = cv2.resize(new_image, (img_size, img_size)).astype('float32') / 255.0
# new_image = np.expand_dims(new_image, axis=0)  # Add batch dimension
# prediction = model.predict(new_image)
# predicted_class = np.argmax(prediction)
# print(f"Predicted Class: {predicted_class}")
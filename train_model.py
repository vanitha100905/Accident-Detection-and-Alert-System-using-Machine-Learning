from tensorflow.keras import models, layers

def create_model():
    model = models.Sequential([
        layers.Conv2D(32, (3, 3), activation='relu', input_shape=(150, 150, 3)),
        layers.MaxPooling2D((2, 2)),
        layers.Conv2D(64, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Conv2D(128, (3, 3), activation='relu'),
        layers.MaxPooling2D((2, 2)),
        layers.Flatten(),
        layers.Dense(512, activation='relu'),
        layers.Dense(1, activation='sigmoid')
    ])

    model.compile(optimizer='adam', 
                  loss='binary_crossentropy', 
                  metrics=['accuracy'])
    
    return model

# Load and preprocess your dataset here
# Assume accident_data is a numpy array of accident and non-accident video frames
# labels is a corresponding list of 1s (accident) and 0s (non-accident)
model = create_model()

# Example training
# model.fit(accident_data, labels, epochs=10, batch_size=32)

# Save the model
model.save('model/accident_detection_model.h5')

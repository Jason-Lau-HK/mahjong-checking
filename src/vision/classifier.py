import os

import numpy as np
import numpy.typing as npt
import tensorflow as tf

from ..mahjong.tiles import label_mapping

class MahjongClassifier:
    def __init__(self, input_shape: tuple[int, int, int] = (128, 128, 3), num_classes: int = 34, model: str | tf.keras.models.Model = "default") -> None:
        self.input_shape = input_shape
        self.num_classes = num_classes           # 34: Excluding flowers and special tiles
        self.model: tf.keras.models.Model | None = None

        if isinstance(model, str):
            if model == "new" or model == "create":
                self.create_model()
            else:
                if model == "default":
                    model = "model_02"
                self.load_model(model)
        elif isinstance(model, tf.keras.models.Model):
            self.model = model
        else:
            self.model = None
    
    def save_model(self, path: str) -> None:
        """Saves the trained model to the specified path."""
        if self.model:
            self.model.save(
                os.path.join(os.path.dirname(os.path.abspath(__file__)), "models", "classifier", path) + ".keras")
        else:
            raise ValueError("MahjongClassifier does not have a model yet.")
    
    def load_model(self, path: str) -> None:
        self.model = tf.keras.models.load_model(
            os.path.join(os.path.dirname(os.path.abspath(__file__)), "models", "classifier", path) + ".keras")
    
    def create_model(self) -> None:
        inputs = tf.keras.Input(shape=self.input_shape)

        x = tf.keras.layers.Rescaling(1./255)(inputs)
        
        x = tf.keras.layers.Conv2D(32, (3, 3), padding='same', activation='relu', kernel_initializer='he_normal')(x)
        x = tf.keras.layers.BatchNormalization()(x)
        x = tf.keras.layers.Conv2D(32, (3, 3), padding='same', activation='relu', kernel_initializer='he_normal')(x)
        x = tf.keras.layers.BatchNormalization()(x)
        shortcut = tf.keras.layers.Conv2D(32, (1, 1), padding='same')(inputs) if self.input_shape[-1] != 32 else inputs
        x = tf.keras.layers.Add()([x, shortcut]) if shortcut.shape[-1] == x.shape[-1] else x
        x = tf.keras.layers.Activation('relu')(x)
        x = tf.keras.layers.MaxPooling2D((2, 2))(x)
        x = tf.keras.layers.Dropout(0.15)(x)

        x = tf.keras.layers.Conv2D(64, (3, 3), padding='same', activation='relu', kernel_initializer='he_normal')(x)
        x = tf.keras.layers.BatchNormalization()(x)
        x = tf.keras.layers.Conv2D(64, (3, 3), padding='same', activation='relu', kernel_initializer='he_normal')(x)
        x = tf.keras.layers.BatchNormalization()(x)
        shortcut = tf.keras.layers.Conv2D(64, (1, 1), padding='same')(x)
        x = tf.keras.layers.Add()([x, shortcut])
        x = tf.keras.layers.Activation('relu')(x)
        x = tf.keras.layers.MaxPooling2D((2, 2))(x)
        x = tf.keras.layers.Dropout(0.25)(x)

        x = tf.keras.layers.Conv2D(128, (3, 3), padding='same', activation='relu', kernel_initializer='he_normal')(x)
        x = tf.keras.layers.BatchNormalization()(x)
        x = tf.keras.layers.Conv2D(128, (3, 3), padding='same', activation='relu', kernel_initializer='he_normal')(x)
        x = tf.keras.layers.BatchNormalization()(x)
        x = tf.keras.layers.Conv2D(128, (3, 3), padding='same', activation='relu', kernel_initializer='he_normal')(x)
        x = tf.keras.layers.BatchNormalization()(x)
        x = tf.keras.layers.MaxPooling2D((2, 2))(x)
        x = tf.keras.layers.Dropout(0.35)(x)

        x = tf.keras.layers.Conv2D(256, (3, 3), padding='same', activation='relu')(x)
        x = tf.keras.layers.BatchNormalization()(x)
        x = tf.keras.layers.MaxPooling2D((2, 2))(x)
        x = tf.keras.layers.Dropout(0.4)(x)

        x = tf.keras.layers.GlobalAveragePooling2D()(x)

        x = tf.keras.layers.Dense(512, activation='relu', kernel_initializer='he_normal')(x)
        x = tf.keras.layers.BatchNormalization()(x)
        x = tf.keras.layers.Dropout(0.45)(x)

        x = tf.keras.layers.Dense(256, activation='relu', kernel_initializer='he_normal')(x)
        x = tf.keras.layers.Dropout(0.3)(x)

        outputs = tf.keras.layers.Dense(self.num_classes, activation='softmax')(x)

        self.model = tf.keras.Model(inputs=inputs, outputs=outputs)
        self.model.compile(optimizer=tf.keras.optimizers.Adam(learning_rate=0.001),
                        loss="sparse_categorical_crossentropy",
                        metrics=["accuracy"])
        
    def summary(self) -> None:
        if self.model:
            self.model.summary()
        else:
            raise ValueError("MahjongClassifier does not have a model yet.")
    
    def train(self, train_data: tf.data.Dataset, validation_data: tf.data.Dataset | None = None,
              batch_size: int = 32, epochs: int = 50, callbacks: list[tf.keras.callbacks.Callback] | None = None) -> tf.keras.callbacks.History:
        
        if validation_data is None:
            validation_data = train_data

        history = self.model.fit(
            train_data, 
            validation_data = validation_data, 
            batch_size = batch_size,
            epochs = epochs, 
            callbacks = callbacks)
        return history

    def classify(self, image: npt.NDArray[np.uint8]) -> tuple[int, float]:
        """Predicts the class of a given image.

        Args:
            image (np.ndarray): Input image of shape (height, width, channels).

        Returns:
            tuple[int, float]: Predicted class index and confidence score.
        """
        if self.model is None:
            raise ValueError("MahjongClassifier does not have a model yet.")
        
        if len(image.shape) == 2:
            image = np.stack((image,)*3, axis=-1)                               # Convert grayscale to RGB by stacking channels
         
        image_resized = tf.image.resize(image, self.model.input_shape[1:-1])    # Resize to input shape
        image_expanded = np.expand_dims(image_resized, axis=0)                  # Add batch dimension

        predictions = self.model.predict(image_expanded, verbose=0)
        prediction = np.argmax(predictions[0])
        confidence = np.max(predictions[0])

        return label_mapping(prediction), confidence
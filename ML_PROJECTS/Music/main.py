#This is my new project

#Describing a Basic CNN

import tensorflow as tf
import numpy as np

X = np.array([1,2,3,4,5,6]).reshape(-1, 1)
y = np.array([4,5,5,6,7,8])

model = tf.keras.Sequential([
    tf.keras.layers.Dense(64, activation="relu", input_shape=(1,)),
    tf.keras.layers.Dense(32, activation="relu"),
    tf.keras.layers.Dense(1)
])

model.compile(optimizer="adam", loss="mse", metrics=["mae"])

model.fit(X, y, epochs=5)

loss, mae = model.evaluate(X, y)
print(f"Mean Absolute Error: {mae:.2f}")


# import tensorflow as tf
# import numpy as np
# X = np.array([1,2,3,4,5,6])
# y = np.array([4,5,5,6,7,8])

# model = tf.keras.Model.Sequential([
#     tf.keras.layers.Dense(64, activation="relu", input_shape=(32, 32, 32)),
#     tf.keras.layers.Dense(32, activation="softmax"),
#     tf.keras.layers.Dense(1)
# ])
# model.compile(X, y, optimizer="adma", loss="cross_binaryentrpy", metrices=["accuracy"])
# model.fit(X, y, epochs = 5)
# loss, accuracy = model.evaluate(X, y)
# print(f"Accuraacy : {accuracy*100:.2f} % ")
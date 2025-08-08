import numpy as np
from sklearn.metrics import classification_report
from typing import Any

MODEL = Any

# Требуется написать классификатор и вывести результаты обучения классификатора
# Структуру файла сохранять не обязательно
#
# Конечным результатом задачи является файлы исходного кода и отчет о качестве
#
# Данные:
# 1) train_x - данные обучения, 2d массив numpy, размерности 60000x784.
# Это 60k изображений. Изображения вытянуты в 1d массив
# 2) train_y - метки обучения, 1d массив numpy, размерности 60000
# 3) test_x - данные для тестирования, 2d массив numpy, размерности 10000x784.
# 4) train_y - метки для тестирования, 1d массив numpy 10000

data = np.load("data/data.npz")
train_x = data["train_x"]
train_y = data["train_y"]
test_x = data["test_x"]
test_y = data["test_y"]
print("Данные обучения (train_x):", type(train_x), train_x.shape)
print("Метки обучения (train_y):", type(train_y), train_y.shape)
print("Данные тестирования (test_x):", type(test_x), test_x.shape)
print("Метки тестирования (test_y):", type(test_y), test_y.shape)
print("Кол-во классов:", num_classes := len(np.unique(train_y)))

def train(x: np.ndarray, y: np.ndarray) -> MODEL:
  """ Обучение модели """
  return None

def test(model: MODEL, test: np.ndarray) -> np.ndarray:
  """ Тестирование данных, модель возвращает предсказанные метки """
  dim, _ = test.shape
  predicted = np.random.randint(0, num_classes, size=dim)
  return predicted

def test_quality(predicted: np.ndarray, labels: np.ndarray) -> str:
  """ Тест качества классификатора, возвращает отчет """
  assert predicted.shape == labels.shape
  return classification_report(labels, predicted)

# Обучение 
model = train(train_x, train_y)
# Тестирование
predicted = test(model, test_x)
# Вывод отчета
print("Отчет качества (test):", test_quality(predicted, test_y))
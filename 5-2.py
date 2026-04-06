import random
import math


def analyze_random_numbers():
    numbers = [random.randint(1, 100) for _ in range(100)]
    mean_value = sum(numbers) / len(numbers)


    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    if n % 2 == 0:

        median_value = (sorted_numbers[n // 2 - 1] + sorted_numbers[n // 2]) / 2
    else:

        median_value = sorted_numbers[n // 2]

  
    variance = sum((x - mean_value) ** 2 for x in numbers) / (len(numbers) - 1)
    stdev_value = math.sqrt(variance)


    total_sum = sum(numbers)

  
    sum_sqrt = math.sqrt(total_sum)


    mean_rounded = round(mean_value, 2)
    median_rounded = round(median_value, 1)
    stdev_rounded = round(stdev_value, 2)
    sum_sqrt_rounded = round(sum_sqrt, 2)


    print(f"Среднее: {mean_rounded}, Медиана: {median_rounded}, "
          f"Стандартное отклонение: {stdev_rounded}, Корень из суммы: {sum_sqrt_rounded}")


# Пример использования
if __name__ == "__main__":
    analyze_random_numbers()

from rectangle_functions import cg_distance, corner_distance

def run_tests():
    print("ТЕСТИРОВАНИЕ ФУНКЦИЙ РАССТОЯНИЯ")
    print("=" * 40)
    
    test_cases = [
        {
            "name": "Пример из задания",
            "coords": (1, 2, 3, 0, 3, 4, 5, 2),
            "expected_cg": 2.83,
            "expected_corner": 5.66
        },
        {
            "name": "Одинаковые прямоугольники", 
            "coords": (0, 0, 2, 2, 0, 0, 2, 2),
            "expected_cg": 0.0,
            "expected_corner": 0.0
        },
        {
            "name": "Смещенные прямоугольники",
            "coords": (0, 0, 1, 1, 2, 2, 3, 3),
            "expected_cg": 2.83,
            "expected_corner": 5.66
        }
    ]
    
    for i, test in enumerate(test_cases, 1):
        print(f"Тест {i}: {test['name']}")
        print(f"Координаты: {test['coords']}")
        
        cg_result = cg_distance(*test['coords'])
        corner_result = corner_distance(*test['coords'])
        
        print(f"cg_distance: {cg_result} (ожидалось: {test['expected_cg']})")
        print(f"corner_distance: {corner_result} (ожидалось: {test['expected_corner']})")
        
        # Проверка результатов
        cg_ok = abs(cg_result - test['expected_cg']) < 0.1
        corner_ok = abs(corner_result - test['expected_corner']) < 0.1
        
        print(f"cg_distance: {'✅ ПРОЙДЕН' if cg_ok else '❌ ОШИБКА'}")
        print(f"corner_distance: {'✅ ПРОЙДЕН' if corner_ok else '❌ ОШИБКА'}")
        print("-" * 30)

if __name__ == "__main__":
    run_tests()
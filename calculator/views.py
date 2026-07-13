from django.shortcuts import render

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
    # можете добавить свои рецепты ;)
}

# Напишите ваш обработчик. Используйте DATA как источник данных
# Результат - render(request, 'calculator/index.html', context)
# В качестве контекста должен быть передан словарь с рецептом:
# context = {
#   'recipe': {
#     'ингредиент1': количество1,
#     'ингредиент2': количество2,
#   }
# }

def index(request):
    """Главная страница со списком доступных рецептов"""
    return render(request, 'calculator/index.html', {'recipes': DATA.keys()})


def recipe_view(request, dish_name):
    """
    Обработчик для отображения рецепта с возможностью указания количества порций.

    Args:
        request: HTTP запрос
        dish_name: название блюда (из URL)

    Returns:
        render: страница с рецептом
        
    """
    # Получаем рецепт из данных
    recipe = DATA.get(dish_name)

    # Если рецепт не найден, возвращаем шаблон с сообщением об ошибке
    if not recipe:
        context = {
            'recipe': {},
            'dish_name': dish_name,
            'error': True
        }
        return render(request, 'calculator/recipe_detail.html', context)

    # Получаем количество порций из GET-параметров (по умолчанию 1)
    servings = request.GET.get('servings', 1)

    try:
        servings = int(servings)
        if servings < 1:
            servings = 1
    except (ValueError, TypeError):
        servings = 1

    # Умножаем каждый ингредиент на количество порций
    multiplied_recipe = {}
    for ingredient, amount in recipe.items():
        multiplied_amount = amount * servings
        if multiplied_amount.is_integer():
            multiplied_amount = int(multiplied_amount)
        multiplied_recipe[ingredient] = multiplied_amount

    # Формируем контекст
    context = {
        'recipe': multiplied_recipe,
        'dish_name': dish_name,
        'servings': servings,
        'error': False
    }

    # Возвращаем отрендеренный шаблон для детального просмотра рецепта
    return render(request, 'calculator/recipe_detail.html', context)

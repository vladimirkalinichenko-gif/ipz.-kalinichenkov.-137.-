
# Импортируем нужные библиотеки
import json  # Для сохранения игры в файл
import os  # Для проверки существования файлов


# ============ КЛАСС АРТЕФАКТА ============
# Артефакт - это предмет, который получает игрок за победу
class Artifact:
    def __init__(self, name, effect_type, effect_value):
        """
        Создаем артефакт:
        name - название артефакта
        effect_type - что усиливает ('HP' или 'damage')
        effect_value - на сколько усиливает
        """
        self.name = name
        self.effect_type = effect_type
        self.effect_value = effect_value


# ============ КЛАСС ПЕРСОНАЖА ============
class Human:
    def __init__(self, name, HP=100, damage=10):
        """
        Создаем базового персонажа:
        name - имя персонажа
        HP - здоровье (Health Points)
        damage - урон от атаки
        """
        self.name = name  # Имя персонажа
        self.HP = HP  # Текущее здоровье
        self.max_HP = HP  # Максимальное здоровье (нужно для лечения)
        self.damage = damage  # Сила атаки
        self.artifacts = []  # Список артефактов персонажа
        self.choices = []  # История выборов игрока (для концовок)

        print(f"Создан персонаж: {self.name} (HP: {self.HP}, Урон: {self.damage})")

    def take_damage(self, damage):
        """
        Персонаж получает урон
        damage - количество урона
        """
        # Уменьшаем здоровье на полученный урон
        self.HP -= damage

        # Выводим сообщение об уроне
        print(f"{self.name} получает {damage} урона. Осталось HP: {max(0, self.HP)}")

        # Проверяем, не умер ли персонаж
        if self.HP <= 0:
            print(f"{self.name} УМЕР!")
            return True  # Возвращаем True, если персонаж умер
        return False  # Возвращаем False, если персонаж выжил

    def attack(self, target):
        """
        Атаковать другого персонажа
        target - цель атаки (объект класса Human)
        """
        # Проверка 1: жив ли атакующий?
        if self.HP <= 0:
            print(f"{self.name} не может атаковать, он мертв!")
            return False

        # Проверка 2: жива ли цель?
        if target.HP <= 0:
            print(f"{target.name} уже мертв, нельзя атаковать!")
            return False

        # Если все проверки пройдены - атакуем
        print(f"{self.name} атакует {target.name}")

        # Запоминаем, что игрок выбрал атаку (для концовки)
        self.choices.append("Атака")

        # Цель получает урон
        return target.take_damage(self.damage)

    @property
    def is_alive(self):
        """
        Свойство, которое проверяет, жив ли персонаж
        Возвращает True, если HP > 0
        """
        return self.HP > 0

    def heal(self):
        """
        Вылечить себя
        Восстанавливает 30 HP
        """
        # Проверяем, жив ли персонаж
        if self.HP <= 0:
            print(f"{self.name} не может лечиться, он мертв!")
            return False

        # Восстанавливаем здоровье (но не больше максимального)
        heal_amount = 30
        old_HP = self.HP
        self.HP = min(self.max_HP, self.HP + heal_amount)
        actual_heal = self.HP - old_HP

        print(f"{self.name} лечится на {actual_heal} HP")
        print(f"Теперь у {self.name} HP: {self.HP}")

        # Запоминаем, что игрок выбрал лечение (для концовки)
        self.choices.append("Лечение")

        return True

    def add_artifact(self, artifact):
        """
        Добавить артефакт персонажу
        artifact - объект класса Artifact
        """
        # Добавляем артефакт в список
        self.artifacts.append(artifact)

        # Применяем эффект артефакта
        if artifact.effect_type == 'HP':
            # Увеличиваем максимальное и текущее здоровье
            self.max_HP += artifact.effect_value
            self.HP += artifact.effect_value
        elif artifact.effect_type == 'damage':
            # Увеличиваем урон
            self.damage += artifact.effect_value

        # Выводим сообщение о получении артефакта
        print(f"\n✨ {self.name} получил артефакт! ✨")
        print(f"Название: {artifact.name}")
        print(f"Эффект: +{artifact.effect_value} к {artifact.effect_type}")
        print(f"Теперь HP: {self.HP}, Урон: {self.damage}")

    def show_stats(self):
        """Показать статистику персонажа"""
        print(f"\n=== СТАТИСТИКА {self.name} ===")
        print(f"Здоровье: {self.HP}/{self.max_HP}")
        print(f"Урон: {self.damage}")
        print(f"Артефактов: {len(self.artifacts)}")

        # Показываем артефакты, если они есть
        if self.artifacts:
            print("\nАртефакты:")
            for artifact in self.artifacts:
                print(f"  - {artifact.name} (+{artifact.effect_value} {artifact.effect_type})")

    def get_save_data(self):
        """
        Получить все данные персонажа для сохранения
        Возвращает словарь с данными
        """
        return {
            'name': self.name,
            'HP': self.HP,
            'max_HP': self.max_HP,
            'damage': self.damage,
            'artifacts': [],  # Здесь будут артефакты
            'choices': self.choices
        }


# ============ КЛАСС ВОИНА ============
class Warrior(Human):
    """Воин - сильный персонаж с большим уроном"""

    def __init__(self, name, HP=120, damage=30):
        # Вызываем конструктор родительского класса
        super().__init__(name, HP, damage)
        print("Класс: Воин")

    def attack(self, target):
        """Воин атакует с бонусом"""
        # Проверки такие же как у обычного персонажа
        if self.HP <= 0:
            print(f"{self.name} не может атаковать, он мертв!")
            return False

        if target.HP <= 0:
            print(f"{target.name} уже мертв, нельзя атаковать!")
            return False

        # Воин атакует сильнее
        print(f"{self.name} яростно атакует {target.name}!")

        # Запоминаем выбор
        self.choices.append("Атака воина")

        # Цель получает урон
        return target.take_damage(self.damage)


# ============ КЛАСС МАГА ============
class Mage(Human):
    """Маг - персонаж с особыми способностями"""

    def __init__(self, name, HP=80, damage=15):
        # Вызываем конструктор родительского класса
        super().__init__(name, HP, damage)
        self.MP = 100  # Мана - для магических способностей
        print("Класс: Маг")

    def attack(self, target):
        """Маг атакует магией"""
        # Проверки
        if self.HP <= 0:
            print(f"{self.name} не может атаковать, он мертв!")
            return False

        if target.HP <= 0:
            print(f"{target.name} уже мертв, нельзя атаковать!")
            return False

        # Маг атакует магией
        print(f"{self.name} атакует магией {target.name}!")

        # Запоминаем выбор
        self.choices.append("Магическая атака")

        # Цель получает урон
        return target.take_damage(self.damage)

    def fireball(self, target):
        """Особая способность мага - огненный шар"""
        # Проверяем, хватает ли маны
        if self.MP < 30:
            print(f"У {self.name} недостаточно маны для огненного шара!")
            return False

        # Тратим ману
        self.MP -= 30

        # Используем способность
        print(f"{self.name} запускает ОГНЕННЫЙ ШАР в {target.name}!")

        # Запоминаем выбор
        self.choices.append("Огненный шар")

        # Сильный урон - в 2 раза больше обычного
        fire_damage = self.damage * 2

        # Цель получает урон
        return target.take_damage(fire_damage)


# ============ КЛАСС БОССА ============
class Boss(Human):
    """Босс - сильный противник"""

    def __init__(self, name, HP=200, damage=25):
        # Вызываем конструктор родительского класса
        super().__init__(name, HP, damage)
        print("Босс создан!")


# ============ СИСТЕМА ИГРЫ ============
class GameSystem:
    """
    Главный класс, который управляет всей игрой:
    - Сохранениями
    - Артефактами
    - Концовками
    """

    def __init__(self):
        """Инициализация системы игры"""
        self.save_file = "game_save.json"  # Файл для сохранения
        self.current_player = None  # Текущий персонаж игрока
        self.endings_unlocked = []  # Разблокированные концовки

        # Список всех артефактов в игре
        self.artifacts_list = [
            Artifact("Меч Героя", "damage", 20),
            Artifact("Щит Защитника", "HP", 50),
            Artifact("Амулет Силы", "damage", 15),
            Artifact("Кольцо Здоровья", "HP", 30),
            Artifact("Плащ Воина", "HP", 40),
            Artifact("Кинжал Тени", "damage", 25)
        ]

        # Номер следующего артефакта для выдачи
        self.next_artifact = 0

        print("Система игры загружена!")

    # ============ РАБОТА С СОХРАНЕНИЯМИ ============

    def save_game(self):
        """Сохранить игру в файл"""
        # Если нет текущего персонажа - нечего сохранять
        if not self.current_player:
            print("Нет персонажа для сохранения!")
            return

        # Собираем данные для сохранения
        save_data = {
            'player_name': self.current_player.name,
            'player_HP': self.current_player.HP,
            'player_max_HP': self.current_player.max_HP,
            'player_damage': self.current_player.damage,
            'player_artifacts': [],  # Здесь будут артефакты
            'player_choices': self.current_player.choices,
            'next_artifact': self.next_artifact,
            'endings_unlocked': self.endings_unlocked
        }

        # Сохраняем артефакты
        for artifact in self.current_player.artifacts:
            artifact_data = {
                'name': artifact.name,
                'effect_type': artifact.effect_type,
                'effect_value': artifact.effect_value
            }
            save_data['player_artifacts'].append(artifact_data)

        # Записываем данные в файл
        with open(self.save_file, 'w') as f:
            json.dump(save_data, f, indent=2)

        print(f"Игра сохранена в файл {self.save_file}")

    def load_game(self):
        """Загрузить игру из файла"""
        # Проверяем, существует ли файл сохранения
        if not os.path.exists(self.save_file):
            print("Сохранение не найдено!")
            return False

        # Читаем данные из файла
        with open(self.save_file, 'r') as f:
            save_data = json.load(f)

        # Восстанавливаем персонажа
        self.current_player = Human(
            save_data['player_name'],
            save_data['player_HP'],
            save_data['player_damage']
        )
        self.current_player.max_HP = save_data['player_max_HP']
        self.current_player.choices = save_data['player_choices']

        # Восстанавливаем артефакты
        for artifact_data in save_data['player_artifacts']:
            artifact = Artifact(
                artifact_data['name'],
                artifact_data['effect_type'],
                artifact_data['effect_value']
            )
            self.current_player.artifacts.append(artifact)

        # Восстанавливаем другие данные
        self.next_artifact = save_data['next_artifact']
        self.endings_unlocked = save_data['endings_unlocked']

        print(f"Игра загружена! Добро пожаловать, {self.current_player.name}!")
        print(f"У вас {len(self.current_player.artifacts)} артефактов")

        return True

    # ============ СОЗДАНИЕ ПЕРСОНАЖА ============

    def create_character(self):
        """Создать нового персонажа"""
        print("\n=== СОЗДАНИЕ ПЕРСОНАЖА ===")

        # Запрашиваем имя персонажа
        name = input("Введите имя персонажа: ")

        # Выбор класса персонажа
        print("\nВыберите класс:")
        print("1. Человек (сбалансированный)")
        print("2. Воин (сильный, много здоровья)")
        print("3. Маг (магические атаки)")

        choice = input("Ваш выбор (1-3): ")

        # Создаем персонажа в зависимости от выбора
        if choice == '1':
            self.current_player = Human(name)
        elif choice == '2':
            self.current_player = Warrior(name)
        elif choice == '3':
            self.current_player = Mage(name)
        else:
            print("Неверный выбор! Создается обычный человек")
            self.current_player = Human(name)

        print(f"Персонаж {self.current_player.name} создан!")

        # Сразу сохраняем нового персонажа
        self.save_game()

        return self.current_player

    # ============ ПОКАЗ КОНЦОВОК ============

    def show_endings(self):
        """Показать разблокированные концовки"""
        if not self.endings_unlocked:
            print("У вас пока нет разблокированных концовок!")
            print("Пройдите битву, чтобы получить концовку!")
            return

        print("\n=== ВАШИ КОНЦОВКИ ===")
        for i, ending in enumerate(self.endings_unlocked, 1):
            print(f"{i}. {ending}")

    def unlock_ending(self, ending_name):
        """Разблокировать новую концовку"""
        # Проверяем, есть ли уже такая концовка
        if ending_name not in self.endings_unlocked:
            # Добавляем концовку
            self.endings_unlocked.append(ending_name)

            # Сохраняем игру
            self.save_game()

            print(f"\n🎉 КОНЦОВКА РАЗБЛОКИРОВАНА! 🎉")
            print(f"{ending_name}")

    # ============ СИСТЕМА АРТЕФАКТОВ ============

    def give_artifact(self):
        """Выдать игроку следующий артефакт"""
        # Проверяем, есть ли еще артефакты
        if self.next_artifact >= len(self.artifacts_list):
            print("Все артефакты уже получены!")
            return

        # Берем следующий артефакт из списка
        artifact = self.artifacts_list[self.next_artifact]

        # Выдаем артефакт игроку
        self.current_player.add_artifact(artifact)

        # Увеличиваем счетчик
        self.next_artifact += 1

        # Сохраняем игру
        self.save_game()

    # ============ БИТВА ============

    def battle(self):
        """Основная битва игры"""
        # Проверяем, есть ли персонаж
        if not self.current_player:
            print("Сначала создайте персонажа!")
            return

        print("\n" + "=" * 50)
        print("БИТВА С БОССОМ")
        print("=" * 50)

        # Создаем босса
        boss = Boss("Король Тьмы", HP=150, damage=20)

        # Создаем союзников
        allies = [
            Human("Дуралей", HP=100, damage=15),
            Human("Дурачок", HP=80, damage=10)
        ]

        print(f"\nБосс: {boss.name} (HP: {boss.HP}, Урон: {boss.damage})")
        print(f"Ваши союзники:")
        for ally in allies:
            print(f"  {ally.name} (HP: {ally.HP})")

        print("\nБитва начинается!\n")

        round_num = 1

        # Главный цикл битвы
        while boss.is_alive and self.current_player.is_alive:
            print(f"--- РАУНД {round_num} ---")
            print(f"Босс: {boss.HP} HP")
            print(f"Вы ({self.current_player.name}): {self.current_player.HP} HP")

            # ===== ВЫБОР ИГРОКА =====
            print("\nВаш ход:")
            print("1. Атаковать босса")
            print("2. Лечить себя")

            # Если игрок - маг, показываем дополнительную опцию
            if isinstance(self.current_player, Mage):
                print("3. Огненный шар (только для мага)")

            choice = input("Выберите действие: ")

            # Обработка выбора игрока
            if choice == '1':
                # Атаковать босса
                self.current_player.attack(boss)
            elif choice == '2':
                # Лечить себя
                self.current_player.heal()
            elif choice == '3' and isinstance(self.current_player, Mage):
                # Огненный шар (только для мага)
                self.current_player.fireball(boss)
            else:
                print("Неверный выбор! Пропускаете ход.")

            # ===== ХОД СОЮЗНИКОВ =====
            if boss.is_alive:
                print("\nХод союзников:")
                for ally in allies:
                    if ally.is_alive:
                        ally.attack(boss)

            # ===== ХОД БОССА =====
            if boss.is_alive:
                print("\nХод босса:")
                # Босс атакует случайную живую цель
                all_targets = [self.current_player] + [a for a in allies if a.is_alive]
                if all_targets:
                    # Импортируем random для выбора случайной цели
                    import random
                    target = random.choice(all_targets)
                    boss.attack(target)

            round_num += 1

        # ===== РЕЗУЛЬТАТ БИТВЫ =====
        print("\n" + "=" * 50)

        if boss.HP <= 0:
            print("ПОБЕДА! Босс повержен!")
            print("=" * 50)

            # Определяем концовку на основе выбора игрока
            # Считаем, сколько раз игрок выбирал атаку и лечение
            attack_count = self.current_player.choices.count("Атака") + \
                           self.current_player.choices.count("Атака воина") + \
                           self.current_player.choices.count("Магическая атака")

            heal_count = self.current_player.choices.count("Лечение")

            # Выбираем концовку
            if attack_count > heal_count:
                ending = "Концовка Воина: Вы сражались до конца"
            elif heal_count > attack_count:
                ending = "Концовка Целителя: Вы заботились о себе"
            else:
                ending = "Концовка Тактика: Вы балансировали между атакой и защитой"

            # Разблокируем концовку
            self.unlock_ending(ending)

            # Выдаем артефакт за победу
            print("\nВы получаете награду!")
            self.give_artifact()

            # Показываем статистику
            self.current_player.show_stats()

            return True
        else:
            print("ПОРАЖЕНИЕ... Босс победил.")
            print("=" * 50)

            # Концовка поражения
            ending = "Концовка Поражения: Вы проиграли битву"
            self.unlock_ending(ending)

            return False

    # ============ ГЛАВНОЕ МЕНЮ ============

    def main_menu(self):
        """Главное меню игры"""
        while True:
            print("\n" + "=" * 50)
            print("ГЛАВНОЕ МЕНЮ ИГРЫ")
            print("=" * 50)

            # Показываем информацию о текущем персонаже
            if self.current_player:
                print(f"Текущий персонаж: {self.current_player.name}")
                print(f"HP: {self.current_player.HP}/{self.current_player.max_HP}")
                print(f"Артефактов: {len(self.current_player.artifacts)}")
                print(f"Концовок: {len(self.endings_unlocked)}")
            else:
                print("Нет активного персонажа")

            print("\n1. Создать нового персонажа")
            print("2. Загрузить сохранение")
            print("3. Начать битву")
            print("4. Показать статистику")
            print("5. Показать концовки")
            print("6. Сохранить игру")
            print("0. Выход")

            choice = input("\nВаш выбор: ")

            if choice == '1':
                # Создать нового персонажа
                self.create_character()

            elif choice == '2':
                # Загрузить сохранение
                self.load_game()

            elif choice == '3':
                # Начать битву
                self.battle()

            elif choice == '4':
                # Показать статистику
                if self.current_player:
                    self.current_player.show_stats()
                else:
                    print("Сначала создайте или загрузите персонажа!")

            elif choice == '5':
                # Показать концовки
                self.show_endings()

            elif choice == '6':
                # Сохранить игру
                if self.current_player:
                    self.save_game()
                else:
                    print("Нет персонажа для сохранения!")

            elif choice == '0':
                # Выход из игры
                print("До свидания!")
                break

            else:
                print("Неверный выбор! Попробуйте снова.")


# ============ ЗАПУСК ИГРЫ ============
if __name__ == "__main__":
    print("ДОБРО ПОЖАЛОВАТЬ В УПРОЩЕННУЮ РОЛЕВУЮ ИГРУ!")
    print("=" * 50)

    # Создаем объект системы игры
    game = GameSystem()

    # Запускаем главное меню
    game.main_menu()
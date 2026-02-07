import random
import os
import file_operations

from faker import Faker

FAKE = Faker("ru_RU")

ALPHABET_SPISOK = {
    'а': 'а͠',
    'б': 'б̋',
    'в': 'в͒͠',
    'г': 'г͒͠',
    'д': 'д̋',
    'е': 'е͠',
    'ё': 'ё͒͠',
    'ж': 'ж͒',
    'з': 'з̋̋͠',
    'и': 'и',
    'й': 'й͒͠',
    'к': 'к̋̋',
    'л': 'л̋͠',
    'м': 'м͒͠',
    'н': 'н͒',
    'о': 'о̋',
    'п': 'п̋͠',
    'р': 'р̋͠',
    'с': 'с͒',
    'т': 'т͒',
    'у': 'й͒͠',
    'ф': 'ф̋̋͠',
    'х': 'х͒͠',
    'ц': 'ц̋',
    'ч': 'ч̋͠',
    'ш': 'ш͒͠',
    'щ': 'щ̋',
    'ъ': 'ъ̋͠',
    'ы': 'ы̋͠',
    'ь': 'ь̋',
    'э': 'э͒͠͠',
    'ю': 'ю̋͠',
    'я': 'я̋',
    'А': 'А͠',
    'Б': 'Б̋',
    'В': 'В͒͠',
    'Г': 'Г͒͠',
    'Д': 'Д̋',
    'Е': 'Е',
    'Ё': 'Ё͒͠',
    'Ж': 'Ж͒',
    'З': 'З̋̋͠',
    'И': 'И',
    'Й': 'Й͒͠',
    'К': 'К̋̋',
    'Л': 'Л̋͠',
    'М': 'М͒͠',
    'Н': 'Н͒',
    'О': 'О̋',
    'П': 'П̋͠',
    'Р': 'Р̋͠',
    'С': 'С͒',
    'Т': 'Т͒',
    'У': 'У͒͠',
    'Ф': 'Ф̋̋͠',
    'Х': 'Х͒͠',
    'Ц': 'Ц̋',
    'Ч': 'Ч̋͠',
    'Ш': 'Ш͒͠',
    'Щ': 'Щ̋',
    'Ъ': 'Ъ̋͠',
    'Ы': 'Ы̋͠',
    'Ь': 'Ь̋',
    'Э': 'Э͒͠͠',
    'Ю': 'Ю̋͠',
    'Я': 'Я̋',
    ' ': ' ',
}


OUTPUT_DIR = "cards"
ABILITIES_LIST = [
    'Стремительный Прыжок',
    'Тайный побег',
    'Ледяной выстрел',
    'Стремительный удар',
    'Электрический выстрел',
    'Кислотный взгляд',
    'Огненный гуленый',
    'Ледяной удар',
]


def generate_character_context(index: int) -> tuple[dict, str]:
    first_name = FAKE.first_name()
    last_name = FAKE.last_name()
    selected_abilities = random.sample(ABILITIES_LIST, k=3)

    def convert_to_runes(text):
        for original, rune in ALPHABET_SPISOK.items():
            text = text.replace(original, rune)
        return text

    ability1_styled = convert_to_runes(selected_abilities[0])
    ability2_styled = convert_to_runes(selected_abilities[1])
    ability3_styled = convert_to_runes(selected_abilities[2])
    
    context = {
        "first_name": first_name,
        "last_name": last_name,
        "job": FAKE.job(),
        "town": FAKE.city(),
        "strength": random.randint(3, 18),
        "agility": random.randint(3, 18),
        "endurance": random.randint(3, 18),
        "intelligence": random.randint(3, 18),
        "luck": random.randint(3, 18),
        "skill": ability1_styled,
        "skill_2": ability2_styled,
        "skill_3": ability3_styled
    }

    clean_name = first_name.replace(' ', '_'), last_name.replace('', '_')
    path_to_file = os.path.join(OUTPUT_DIR, f"card_{index}_{clean_name}.svg")

    return context, path_to_file


def generate_cards(count: int = 10) -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    for i in range(1, count + 1):
        context, path_to_file = generate_character_context(i)
        file_operations.render_template("charsheet.svg", path_to_file, context)


if __name__ == "__main__":
    generate_cards()

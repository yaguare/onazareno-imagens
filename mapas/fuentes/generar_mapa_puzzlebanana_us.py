"""Mapa de Enlaces iluminados de puzzlebanana.com/us (inglés de EE. UU., quizzes y tests).

Una fila por post: (slug, [formas]). Todos los posts ya existen (publicados o agendados).
Aprobado por Daniel el 09/12/2026 (mapa + grillas en un hub).

Ojo: las preguntas del juego (div.bq-item), los resultados de los tests (div.bt-item,
div.bt-result) y el mapa (div.pbm) llevan la clase ei-nao, así que solo se marcan la intro
y los párrafos "How the quiz works" / "How the scoring works". Formas con mayúsculas exactas.

Uso: python3 generar_mapa_puzzlebanana_us.py <version>  -> escribe ../puzzlebanana-us.json
"""
import json, sys, os

FILAS = [
    # ---- tanda 1 ----
    ("general-knowledge-quiz", ["general knowledge quiz", "general knowledge"]),
    ("true-or-false-questions", ["true or false quiz", "true or false questions"]),
    ("hard-trivia-questions", ["hard trivia questions", "hard trivia"]),
    ("geography-trivia-questions", ["geography trivia"]),
    ("animal-trivia-questions", ["animal trivia"]),
    ("fun-trivia-questions-for-adults", ["trivia questions for adults", "trivia for adults"]),
    ("history-quiz", ["history quiz"]),
    ("movie-trivia-questions", ["movie trivia"]),
    ("pub-quiz-questions", ["pub quiz"]),
    # ---- tanda 2 ----
    ("science-quiz", ["science quiz", "science trivia"]),
    ("disney-trivia-questions", ["Disney trivia", "Disney"]),
    ("sports-trivia-questions", ["sports trivia"]),
    ("state-capitals-quiz", ["state capitals quiz", "state capitals"]),
    ("music-trivia-questions", ["music trivia"]),
    ("human-body-quiz", ["human body"]),
    ("harry-potter-trivia", ["Harry Potter", "Hogwarts"]),
    ("us-history-quiz", ["American history", "U.S. history"]),
    ("food-trivia-questions", ["food trivia"]),
    ("nfl-trivia-questions", ["NFL"]),
    ("space-quiz", ["space quiz", "solar system", "astronomy"]),
    ("easy-trivia-questions", ["easy trivia"]),
    ("flag-quiz", ["flags of the world", "flag quiz"]),
    ("80s-trivia-questions", ["1980s"]),
    ("ocean-animals-quiz", ["sea creatures", "ocean animals"]),
    ("tricky-questions", ["trick questions", "tricky questions"]),
    ("nba-quiz", ["NBA"]),
    ("tv-trivia-questions", ["TV trivia"]),
    ("world-capitals-quiz", ["world capitals", "capital cities"]),
    ("dog-trivia-questions", ["dog lovers", "dog breeds"]),
    ("world-war-2-quiz", ["World War II", "WWII"]),
    ("90s-trivia-questions", ["1990s"]),
    ("math-quiz", ["math quiz", "math trivia"]),
    ("soccer-trivia-questions", ["soccer trivia"]),
    ("trivia-questions-for-kids", ["trivia questions for kids", "trivia for kids"]),
    ("50-states-quiz", ["50 states"]),
    ("olympics-trivia", ["Olympic Games", "Olympics"]),
    ("pop-culture-trivia", ["pop culture"]),
    ("book-trivia-questions", ["book trivia", "literature quiz"]),
    ("dinosaur-quiz", ["dinosaurs"]),
    # ---- tanda 3 ----
    ("new-york-trivia", ["New York State"]),  # "Empire State" no: choca con Empire State Building (Percy Jackson)
    ("frozen-trivia", ["Frozen", "Arendelle"]),
    ("star-wars-trivia", ["Star Wars"]),
    ("bible-trivia", ["Bible"]),
    ("texas-trivia", ["Lone Star State", "Texas"]),
    ("friends-trivia", ["Central Perk", "sitcom Friends"]),
    ("little-mermaid-trivia", ["The Little Mermaid", "Little Mermaid"]),
    ("presidents-quiz", ["U.S. presidents", "presidents quiz"]),
    ("pokemon-quiz", ["Pokémon"]),
    ("lord-of-the-rings-trivia", ["The Lord of the Rings", "Lord of the Rings", "Middle-earth"]),
    ("california-trivia", ["Golden State", "California"]),
    ("lion-king-trivia", ["The Lion King", "Lion King"]),
    ("taylor-swift-trivia", ["Taylor Swift"]),
    ("true-or-false-science-questions", ["science myths"]),
    ("the-office-trivia", ["The Office", "Dunder Mifflin"]),
    ("marvel-trivia", ["Marvel Cinematic Universe", "Marvel"]),
    ("cat-trivia", ["cat lovers"]),
    ("florida-trivia", ["Sunshine State", "Florida"]),
    ("toy-story-trivia", ["Toy Story"]),
    ("hunger-games-trivia", ["The Hunger Games", "Hunger Games"]),
    ("greek-mythology-quiz", ["Greek mythology", "Greek gods"]),
    ("super-mario-trivia", ["Super Mario", "Mario"]),
    ("ohio-trivia", ["Buckeye State", "Ohio"]),
    ("simpsons-trivia", ["The Simpsons", "Simpsons"]),
    ("jurassic-park-trivia", ["Jurassic Park"]),
    ("trivia-questions-for-seniors", ["trivia questions for seniors", "trivia for seniors"]),
    ("finding-nemo-trivia", ["Finding Nemo"]),
    ("beatles-trivia", ["Beatles"]),
    ("ancient-egypt-quiz", ["ancient Egypt", "Ancient Egypt", "pharaohs"]),
    ("spider-man-trivia", ["Spider-Man"]),
    ("michigan-trivia", ["Great Lakes State", "Michigan"]),
    ("stranger-things-trivia", ["Stranger Things"]),
    ("aladdin-trivia", ["Aladdin"]),
    ("baseball-trivia", ["Major League Baseball", "baseball"]),
    ("back-to-the-future-trivia", ["Back to the Future"]),
    ("state-abbreviations-quiz", ["state abbreviations", "postal abbreviations"]),
    ("percy-jackson-quiz", ["Percy Jackson"]),
    ("weather-quiz", ["weather quiz"]),
    ("north-carolina-trivia", ["Tar Heel State", "North Carolina"]),
    ("beauty-and-the-beast-trivia", ["Beauty and the Beast"]),
    ("game-of-thrones-trivia", ["Game of Thrones", "Westeros"]),
    ("minecraft-quiz", ["Minecraft"]),
    ("titanic-quiz", ["Titanic"]),
    ("true-or-false-questions-for-kids", ["true or false questions for kids"]),
    ("batman-trivia", ["Batman", "Dark Knight"]),
    ("moana-trivia", ["Moana"]),
    ("spongebob-trivia", ["SpongeBob", "Bikini Bottom"]),
    ("inventions-quiz", ["inventions", "inventors"]),
    ("country-music-trivia", ["country music"]),
    ("state-flags-quiz", ["state flags"]),
    ("pirates-of-the-caribbean-trivia", ["Pirates of the Caribbean"]),
    ("encanto-trivia", ["Encanto"]),
    ("seinfeld-trivia", ["Seinfeld"]),
    ("periodic-table-quiz", ["periodic table"]),
    ("bird-quiz", ["bird quiz", "bird species"]),
    ("hobbit-trivia", ["The Hobbit", "Bilbo"]),
    ("shrek-trivia", ["Shrek"]),
    ("disney-princess-quiz", ["Disney princesses", "Disney princess"]),
    ("narnia-quiz", ["Narnia"]),
    ("wizard-of-oz-trivia", ["The Wizard of Oz", "Wizard of Oz"]),
    # ---- fun tests (cat 25) ----
    ("fun-personality-test", ["personality test"]),
    ("couples-quiz", ["couples quiz"]),
    ("fun-iq-test", ["IQ test"]),
    ("silly-personality-quiz", ["silly personality quiz"]),
    ("best-friend-quiz", ["best friend quiz"]),
    ("love-quiz", ["love style", "love quiz"]),
    ("introvert-extrovert-quiz", ["introvert", "extrovert", "ambivert"]),
    ("fun-career-quiz", ["career quiz"]),
    ("am-i-a-fun-person-quiz", ["fun person"]),
    ("fun-stress-test", ["stress test"]),
    # ---- juego de mapa ----
    ("us-map-quiz", ["U.S. map", "map quiz"]),
    ("state-capitals-map-quiz", ["capitals map"]),
    # ---- tanda 4 ----
    ("europe-countries-quiz", ["European countries", "Europe"]),
    ("my-little-pony-quiz", ["My Little Pony", "Equestria"]),
    ("shark-quiz", ["sharks"]),
    ("dragon-ball-quiz", ["Dragon Ball"]),
    ("super-bowl-trivia", ["Super Bowl"]),
    ("twilight-trivia", ["Twilight saga", "Twilight"]),
    ("naruto-quiz", ["Naruto"]),
    ("kpop-quiz", ["K-pop"]),
    ("world-history-trivia", ["world history"]),
    ("sonic-quiz", ["Sonic the Hedgehog", "Sonic"]),
    ("nhl-quiz", ["NHL", "Stanley Cup"]),
    ("brooklyn-99-quiz", ["Brooklyn Nine-Nine", "Brooklyn 99"]),
    ("one-piece-quiz", ["One Piece"]),
    ("70s-trivia", ["1970s"]),
    ("biology-trivia", ["biology"]),
    ("wwe-trivia", ["WWE", "WrestleMania"]),
    ("horror-movie-trivia", ["horror movies", "horror films"]),
    ("trivia-questions-for-teens", ["trivia questions for teens", "trivia for teens"]),
    ("anime-trivia", ["anime"]),
    ("michael-jackson-trivia", ["Michael Jackson", "King of Pop"]),
    ("horse-quiz", ["horses"]),
    ("world-cup-quiz", ["World Cup"]),
    ("south-park-quiz", ["South Park"]),
    ("family-trivia-questions", ["family game night", "family trivia"]),
    ("video-game-trivia", ["video games"]),
    ("2000s-trivia", ["2000s"]),
    ("physics-quiz", ["physics"]),
    ("car-trivia", ["car trivia"]),
    ("road-trip-trivia", ["road trip"]),
    ("riddle-quiz", ["riddles", "brain teasers"]),
]


def main(version):
    entradas, vistos = [], {}
    for slug, formas in FILAS:
        for f in formas:
            if f in vistos and vistos[f] != slug:
                raise SystemExit(f'Forma duplicada: {f!r} -> {vistos[f]} y {slug}')
            vistos[f] = slug
            entradas.append([f, slug])
    out = {"sitio": "puzzlebanana.com/us", "version": version, "tope": 30, "entradas": entradas}
    dest = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'puzzlebanana-us.json')
    json.dump(out, open(dest, 'w', encoding='utf-8'), ensure_ascii=False)
    print(len({s for _, s in entradas}), 'slugs,', len(entradas), 'formas ->', dest)


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '0')

import json
E=[]
def add(slug,*forms):
    for f in forms: E.append([f,slug])
# franchises / series
add('friends-quiz','Friends'); add('harry-potter-quiz','Harry Potter','Hogwarts'); add('star-wars-quiz','Star Wars')
add('the-office-quiz','The Office','Dunder Mifflin'); add('seinfeld-quiz','Seinfeld')
add('marvel-quiz','Marvel Cinematic Universe','Marvel','Avengers'); add('lord-of-the-rings-quiz','The Lord of the Rings','Lord of the Rings','Middle-earth')
add('breaking-bad-quiz','Breaking Bad'); add('stranger-things-quiz','Stranger Things'); add('the-simpsons-quiz','The Simpsons')
add('jurassic-park-quiz','Jurassic Park','Jurassic World'); add('greys-anatomy-quiz',"Grey's Anatomy"); add('brooklyn-nine-nine-quiz','Brooklyn Nine-Nine')
add('hunger-games-quiz','The Hunger Games','Hunger Games'); add('james-bond-quiz','James Bond','007'); add('south-park-quiz','South Park')
add('vampire-diaries-quiz','The Vampire Diaries','Vampire Diaries'); add('twilight-quiz','Twilight'); add('tv-shows-quiz','The Twilight Zone','Twilight Zone','Emmy Awards','Emmy Award')
add('disney-movies-quiz','Disney'); add('downton-abbey-quiz','Downton Abbey'); add('pixar-quiz','Pixar')
add('netflix-series-quiz','Netflix'); add('oscars-quiz','Academy Awards','Academy Award','Oscars','Oscar')
add('horror-movies-quiz','horror movies','horror films'); add('movie-quotes-quiz','movie quotes','famous lines')
add('80s-movies-quiz','1980s'); add('90s-movies-quiz','1990s'); add('sitcoms-quiz','sitcoms')
add('titanic-quiz','Titanic')
add('walter-white-quiz','Walter White'); add('jesse-pinkman-quiz','Jesse Pinkman')
# tanda 2 (14 dic): series/franquicias y generales
add('game-of-thrones-quiz','Game of Thrones'); add('how-i-met-your-mother-quiz','How I Met Your Mother')
add('2000s-movies-quiz','2000s'); add('sci-fi-movies-quiz','sci-fi movies','science fiction films','science fiction movies')
add('walking-dead-quiz','The Walking Dead','Walking Dead'); add('pirates-of-the-caribbean-quiz','Pirates of the Caribbean')
add('big-bang-theory-quiz','The Big Bang Theory','Big Bang Theory'); add('godfather-quiz','The Godfather')
add('action-movies-quiz','action movies','action films'); add('cartoons-quiz','cartoons')
add('back-to-the-future-quiz','Back to the Future'); add('gilmore-girls-quiz','Gilmore Girls'); add('indiana-jones-quiz','Indiana Jones')
add('romantic-comedies-quiz','romantic comedies','rom-coms'); add('70s-movies-quiz','1970s')
add('supernatural-quiz','Supernatural'); add('fast-and-furious-quiz','Fast & Furious','Fast &amp; Furious','Fast and Furious')
add('sopranos-quiz','The Sopranos','Sopranos'); add('shrek-quiz','Shrek')
add('reality-tv-quiz','reality TV','reality shows'); add('movie-villains-quiz','movie villains')
add('squid-game-quiz','Squid Game'); add('modern-family-quiz','Modern Family'); add('spider-man-quiz','Spider-Man')
add('parks-and-recreation-quiz','Parks and Recreation'); add('musicals-quiz','musicals'); add('classic-movies-quiz','classic movies','classic films')
# actors
for n in ['Tom Hanks','Meryl Streep','Leonardo DiCaprio','Julia Roberts','Brad Pitt','Denzel Washington','Jennifer Lawrence','Tom Cruise','Robert De Niro','Angelina Jolie','Morgan Freeman','Sandra Bullock','Johnny Depp','Nicole Kidman','Harrison Ford','Kate Winslet','Keanu Reeves','Scarlett Johansson','Will Smith','Margot Robbie','Jennifer Aniston','Zendaya','George Clooney','Ryan Reynolds','Emma Stone','Dwayne Johnson','Al Pacino','Matt Damon','Anne Hathaway','Audrey Hepburn','Chris Hemsworth','Natalie Portman','Jack Nicholson','Halle Berry','Marilyn Monroe','Ryan Gosling','Viola Davis','Jim Carrey']:
    add(n.lower().replace(' ','-')+'-quiz',n)
add('robert-downey-jr-quiz','Robert Downey Jr.'); add('timothee-chalamet-quiz','Timothée Chalamet','Timothee Chalamet')
forms=[f for f,_ in E]; assert len(forms)==len(set(forms))
json.dump({'version':'2026-12-14.3','sitio':'monoludic.com/us','tope':10,'entradas':E},open('monoludic-us.json','w'),ensure_ascii=False,indent=0)
print(len(E),len(set(s for _,s in E)))

# Kari_teszt — elkülönített tesztkörnyezet

Az éles forrás pillanatképe: 603ff5eed149db2d12dac0782edf7a20ef06dd87. Az eredeti src/index.html változatlan. Az eredeti éles workflow csak nem futtatható mintaként található itt (.github/production-pages.yml.example). A teszt workflow nem használ Secretet, és nincs időzítve. A test_puzzles.json az eredeti 22 javított, előre generált feladványt tartalmazza (nyilvános, megfejtésekkel). A build_test.py az éles validátort és kitöltőbetű-algoritmust használja, majd a 22 külön HTML oldalhoz tesztnavigációt és külön mentésazonosítót ad. A nyilvános adatokat törlés után is megőrizheti más.

Helyi build: python build_test.py
Helyi futtatás: python -m http.server 8000 --directory dist

GitHub Pages: Settings → Pages → Source: GitHub Actions. Éles repository: nem módosítandó ebből a tesztből.

## Mobilos javítás tesztelése

A build a `compact_puzzles.py` segítségével csak a 06, 07, 09 és 16 feladványt generálja újra, 7×8 illetve 8×8 méretre. A 16. feladványban a KARÁCSONYFATALP helyett FENYŐÁG szerepel; minden megfejtés változatlan. Az eredeti test_puzzles.json megmarad referenciaként. A mobilos rács minden napnál a képernyő magasságához és szélességéhez igazodik; a rács mellett görgethető sáv, illetve koppintásos mód áll rendelkezésre. Csak tesztkörnyezet, nem élesítés.

# Kari_teszt — elkülönített tesztkörnyezet

A tesztkörnyezet az éles játék forrásából készül, de kizárólag ebben a repositoryban módosítjuk. Az éles repository és annak időzített publikálása nem érintett.

- A `word_lists.json` tartalmazza a felhasználó által feltöltött ZIP mind a 22 szólistáját.
- A `test_puzzles.json` szolgáltatja a már jóváhagyott dátumokat, utcaneves megfejtéseket és gratuláló üzeneteket.
- Az `optimized_layouts.json` a kitöltőbetűk minimalizálásával előállított kompakt rácsokat tárolja; a `refresh_puzzles.py` ellenőrzi a szólistákat, megfejtéseket és az egyértelmű szóelőfordulásokat.
- A `build_test.py` minden nap külön HTML oldalt készít, tesztnavigációval és elkülönített helyi mentésazonosítóval.
- A betűrács mobilon az éles változattal egyezően a teljes rendelkezésre álló szélességet kihasználja.
- A kijelölés/görgetés közötti váltógomb és annak JavaScript-kódja eltávolítva. Az eredeti húzásos kijelölés és a két végpont megérintésével történő kijelölés megmarad.

Helyi build: `python build_test.py`
Helyi futtatás: `python -m http.server 8000 --directory dist`

GitHub Pages: Settings → Pages → Source: GitHub Actions.

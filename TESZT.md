# Kari_teszt — elkülönített tesztkörnyezet

A tesztkörnyezet az éles játék forrásából készül, de kizárólag ebben a repositoryban módosítjuk. Az éles repository és annak időzített publikálása nem érintett.

- A `word_lists.json` tartalmazza a felhasználó által feltöltött ZIP mind a 22 szólistáját.
- A `test_puzzles.json` szolgáltatja a már jóváhagyott dátumokat, utcaneves megfejtéseket és gratuláló üzeneteket.
- A `refresh_puzzles.py` az eredeti elhelyezési és validációs függvényekkel közel négyzetes, közepes nehézségű rácsot állít elő minden napra; a megfejtés betűi megmaradnak, csak a fölösleges mezőket tölti ki a kitöltőbetű-generátor.
- A `build_test.py` minden nap külön HTML oldalt készít, tesztnavigációval és elkülönített helyi mentésazonosítóval.
- A betűrács mobilon a képernyő méretéhez igazodik; a rács két oldalán szabad sáv marad az oldal görgetéséhez.
- A kijelölés/görgetés közötti váltógomb és annak JavaScript-kódja eltávolítva. Az eredeti húzásos kijelölés és a két végpont megérintésével történő kijelölés megmarad.

Helyi build: `python build_test.py`
Helyi futtatás: `python -m http.server 8000 --directory dist`

GitHub Pages: Settings → Pages → Source: GitHub Actions.

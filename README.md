# CAT SITTING PLANNER
Cat Sitting Planner je web aplikacija za upravljanje boravcima mačaka u okviru usluge čuvanja mačaka.

Aplikacija omogućuje evidentiranje osnovnih podataka o mački i njezinu boravku, uključujući ime, pasminu, spol, starost, datum dolaska, datum odlaska i dodatne napomene.

Korisnik putem aplikacije može dodavati nove boravke, pregledavati postojeće zapise, uređivati i brisati podatke, pretraživati boravke prema imenu mačke te ih filtrirati prema statusu i sortirati prema datumu dolaska. Status boravka određuje se automatski na temelju datuma dolaska i odlaska, čime je omogućena podjela na nadolazeće, aktivne i završene boravke.

Aplikacija također sadrži vizualni pregled podataka kroz grafikone koji prikazuju broj boravaka prema statusu, spolu i mjesecu dolaska. Na taj način korisnik može brzo dobiti pregled trenutnih i prethodnih boravaka te osnovnu statistiku poslovanja.

## USE CASE DIJAGRAM

![Use case dijagram ](docs/use-case.png)

## FUNKCIONALNOSTI
- Dodavanje novog boravka
- Pregled svih boravaka
- Uređivanje podataka o boravku
- Brisanje boravka
- Pretraživanje po imenu mačke
- Filtriranje po statusu boravka
- Sortiranje po datumu dolaska
- Automatsko određivanje statusa boravka prema datumima
- Prikaz statistike boravaka po statusu
- Prikaz statistike boravaka po spolu
- Prikaz statistike boravaka prema mjesecu dolaska

## KAKO POKRENUTI APLIKACIJU

### LOKALNO

1. Klonirajte repozitorij:

   ```bash
    git clone https://github.com/danijelaperic/cat-sitting-plnaner.git 
    cd cat-sitting-planner

2. Instalirajte potrebne pakete:
   ```bash
   pip install -r requirements.txt
   ```
3. Pokrenite aplikaciju:
   ```bash
   python app.py
   ```
4. Otvorite preglednik:
   ```text
   http://127.0.0.1:8080
   ```
### POMOĆU DOCKERA

1.Izgradite Docker image
  ```bash
  docker build -t cat-sitting-planner .
  ```
2.Pokrenite container:
   ```bash
   docker run --rm -p 8080:8080 cat-sitting-planner
   ```
3.Otvorite preglednik:
 ```text
http://127.0.0.1:8080
```
## TEHNOLOGIJE 

1. Backend: Python, Flask, PonyORM, SQLite
2. Frontend: HTML,CSS, JavaScript
3. Vizualizacija podataka: Chart.js
4. Docker: Dockerfile

## AUTOR

Danijela Perić
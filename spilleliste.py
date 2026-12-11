from sang import Sang

class Spilleliste:
    def __init__(self, listenavn):
        self._sanger = []
        self._navn = listenavn

    def lesFraFil(self, filnavn):
        # Splitter linjene i musikkfilen samt oppretter sangobjekt per linje
        with open(filnavn) as musikk:
            for linje in musikk:
                linje = linje.strip()
                # Hopper over tomme linjer (f.eks. tom linje sist i filen)
                if not linje:
                    continue
                tittel, skilletegn, artist = linje.partition(";")
                # Hopper over linjer som ikke har formatet tittel;artist
                if not skilletegn:
                    print(f"Hopper over ugyldig linje i {filnavn}: {linje}")
                    continue
                self._sanger.append(Sang(artist, tittel))

    def leggTilSang(self, nySang):
        self._sanger.append(nySang)

    def fjernSang(self, sang):
        # Sletter Sang-objektet som sang-parameteren refererer til
        self._sanger.remove(sang)

    def spillSang(self, sang):
        # Kaller på spill-metoden til Sang-objektet sang-parameteren refererer til
        sang.spill()

    def spillAlle(self):
        for sang in self._sanger:
            sang.spill()

    def finnSang(self, tittel):
        for sang in self._sanger:
            if sang.sjekkTittel(tittel):
                # Returnerer første sang som oppfyller tittelkriteriet
                return sang
        # None vil kun returneres dersom ingen sanger er funnet i sanglista
        return None

    def hentArtistUtvalg(self, artistnavn):
        return [sang for sang in self._sanger if sang.sjekkArtist(artistnavn)]

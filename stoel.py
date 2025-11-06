class Stoel:
    def __init__(self, kleur, zithoogte):
        self.kleur = kleur
        self.zithoogte = zithoogte

    def toon_informatie(self):
        print(f"De stoel is: {self.kleur}")
        print(f"Zithoogte {self.kleur}e stoel: {self.zithoogte}")

    def verstel_hoogte(self, nieuwe_hoogte):
        self.zithoogte = nieuwe_hoogte
        print(f"Zithoogte na verstelling: {self.zithoogte}")



if __name__ == "__main__":
    # Maak een stoelobject
    rode_stoel = Stoel("rood", 60)

    # Toon info van de stoel
    rode_stoel.toon_informatie()

    # Verstel de hoogte
    rode_stoel.verstel_hoogte(70)

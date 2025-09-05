class Osoba:
    def __init__(self, meno):
        self.meno = meno
        self.manzelka = None

    def pridaj_manzelku(self, manzelka):
        self.manzelka = manzelka
        if manzelka.manzelka is None:
            manzelka.pridaj_manzelku(self)

    def zobraz_info(self):
        print(f" Meno: {self.meno} ")

class Dieta(Osoba):
    def __init__(self, meno, rodicia):
        super(). __init__(meno)
        self.rodicia = rodicia
        self.deti = []


    def pridaj_dieta(self, dieta):
        self.deti.append(dieta)

    def zobraz_info(self):
        super().zobraz_info()
        mena_rodicov = ", ". join([r.meno for r in self.rodicia])
        print(f"Rodicia: {mena_rodicov}")


        if self.manzelka:
            print(f"Manzelka: {self.manzelka.meno}")

        if self.deti:
            mena_deti = ", ".join([d.meno for d in self.deti])
            print(f"Det: {mena_deti}")

# ja a moji rodicia

otec = Osoba("Rudolf")
mama = Osoba("Ivana")
ja = Dieta("Jaroslav", rodicia=[otec, mama])


# moja manzelka
manzelka = Osoba("Janka")
ja.pridaj_manzelku(manzelka)

# moje deti s manzelkou
dieta1 = Dieta("Oliver", rodicia = [ja, manzelka])
dieta2 = Dieta("Teodor", rodicia = [ja, manzelka])

# pridaj deti k nam
ja.pridaj_dieta(dieta1)
ja.pridaj_dieta(dieta2)

rodina = [otec, mama, ja, manzelka, dieta1, dieta2]
print("--- Toto je moja rodina ---")
for clen in rodina:
    clen.zobraz_info()
    print("-" * 15)
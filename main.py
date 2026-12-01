priorytet = {"+": 1, "-": 1, "*": 2, "/": 2}

def onp_normalna(onp):
    stos = []

    for i in onp.split():
        if i in priorytet:
            if len(stos) < 2:
                return "Niepoprawne"

            b = stos.pop()
            a = stos.pop()

            stos.append("(" + a + i + b + ")")

        elif i.isdigit():
            stos.append(i)
        else:
            return "Niepoprawne"

    if len(stos) != 1:
        return "Niepoprawne"

    return stos[0]


def normalna_onp(wyrazenie):
    wyjscie = []
    stos = []
    wynik = ""

    for znak in "()+-*/":
        wyrazenie = wyrazenie.replace(znak, " " + znak + " ")

    for i in wyrazenie.split():
        if i in priorytet:
            while len(stos) > 0:
                if stos[-1] == "(":
                    break
                if priorytet[stos[-1]] < priorytet[i]:
                    break

                wyjscie.append(stos.pop())

            stos.append(i)

        elif i == "(":
            stos.append(i)

        elif i == ")":
            while stos[-1] != "(":
                wyjscie.append(stos.pop())
            stos.pop()

        else:
            wyjscie.append(i)

    while len(stos) > 0:
        wyjscie.append(stos.pop())

    for i in wyjscie:
        wynik += i + " "
    return wynik.strip()
import math

ii = 0

namen = ["a", "b", "c", "ap", "ß", "y"]

werte = [float(x) for x in input("Bitte tragen sie die werte in volgender reinfolge ein(a, b, c, a, ß, y) gieb als wert 0 wen nicht vorhanden: ").split()]

dreieck = {name: w for name, w in zip(namen, werte)}

fehlenderwerte  = [name for name, w in dreieck.items() if w == 0]

if sum(1 for w in dreieck.values() if w !=0) < 3:
    print("FEHLENDER WERTE")
    exit()




bekannte_werte = sum(1 for w in werte if w != 0)

if bekannte_werte < 3:
    print("Fehler: Es müssen mindestens 3 Werte bekannt sein, um das Dreieck zu berechnen.")
    exit()  


def claculate (dreieck, fehlendewerte):
    while any(dreieck[v] == 0 for v in dreieck):
        for v in fehlendewerte:
            if v == "a":
                if dreieck["b"] and dreieck["ß"] and dreieck["ap"]:
                    dreieck["a"] = dreieck["b"] / math.sin(math.radians(dreieck["ß"])) * math.sin(math.radians(dreieck["ap"]))
                elif dreieck["c"] and dreieck["y"] and dreieck["ap"]:
                    dreieck["a"] = dreieck["c"] / math.sin(math.radians(dreieck["y"])) * math.sin(math.radians(dreieck["ap"]))
            elif v == "b":
                if dreieck["a"] and dreieck["ap"] and dreieck["ß"]:
                    dreieck["b"] = dreieck["a"] / math.sin(math.radians(dreieck["ap"])) * math.sin(math.radians(dreieck["ß"]))
                elif dreieck["c"] and dreieck["y"] and dreieck["ß"]:
                    dreieck["b"] = dreieck["c"] / math.sin(math.radians(dreieck["y"])) * math.sin(math.radians(dreieck["ß"]))
            elif v == "c":
                if dreieck["a"] and dreieck["ap"] and dreieck["y"]:
                    dreieck["c"] = dreieck["a"] / math.sin(math.radians(dreieck["ap"])) * math.sin(math.radians(dreieck["y"]))
                elif dreieck["b"] and dreieck["ß"] and dreieck["y"]:
                    dreieck["c"] = dreieck["b"] / math.sin(math.radians(dreieck["ß"])) * math.sin(math.radians(dreieck["y"]))

            elif v == "ap":
                if dreieck["ß"] != 0 and dreieck["y"] != 0:
                    dreieck["ap"] = 180 - (dreieck["ß"] + dreieck["y"])
                elif dreieck["a"] != 0 and dreieck["b"] != 0 and dreieck["ß"] != 0:
                    sin_ap = math.sin(math.radians(dreieck["ß"])) / dreieck["b"] * dreieck["a"]
                    sin_ap = max(-1, min(1, sin_ap))
                    dreieck["ap"] = math.degrees(math.asin(sin_ap))
                elif dreieck["c"] != 0 and dreieck["a"] != 0 and dreieck["y"] != 0:
                    sin_ap = math.sin(math.radians(dreieck["y"])) / dreieck["c"] * dreieck["a"]
                    sin_ap = max(-1, min(1, sin_ap))
                    dreieck["ap"] = math.degrees(math.asin(sin_ap))

            elif v == "ß":
                if dreieck["ap"] != 0 and dreieck["y"] != 0:
                    dreieck["ß"] = 180 - (dreieck["ap"] + dreieck["y"])
                elif dreieck["a"] != 0 and dreieck["ap"] != 0 and dreieck["b"] != 0:
                    sin_beta = math.sin(math.radians(dreieck["ap"])) / dreieck["a"] * dreieck["b"]
                    sin_beta = max(-1, min(1, sin_beta))
                    dreieck["ß"] = math.degrees(math.asin(sin_beta))
                elif dreieck["c"] != 0 and dreieck["y"] != 0 and dreieck["b"] != 0:
                    sin_beta = math.sin(math.radians(dreieck["y"])) / dreieck["c"] * dreieck["b"]
                    sin_beta = max(-1, min(1, sin_beta))
                    dreieck["ß"] = math.degrees(math.asin(sin_beta))

            elif v == "y":
                if dreieck["ap"] != 0 and dreieck["ß"] != 0:
                    dreieck["y"] = 180 - (dreieck["ap"] + dreieck["ß"])
                elif dreieck["c"] != 0 and dreieck["a"] != 0 and dreieck["ap"] != 0:
                    sin_gamma = math.sin(math.radians(dreieck["ap"])) / dreieck["a"] * dreieck["c"]
                    sin_gamma = max(-1, min(1, sin_gamma))
                    dreieck["y"] = math.degrees(math.asin(sin_gamma))
                elif dreieck["b"] != 0 and dreieck["c"] != 0 and dreieck["ß"] != 0:
                    sin_gamma = math.sin(math.radians(dreieck["ß"])) / dreieck["b"] * dreieck["c"]
                    sin_gamma = max(-1, min(1, sin_gamma))
                    dreieck["y"] = math.degrees(math.asin(sin_gamma))

            
    return dreieck

dreieck = claculate(dreieck, fehlenderwerte)

print("DIe werte sind")
for k, v in dreieck.items():
    print(f"{k} = {v:.2f}")
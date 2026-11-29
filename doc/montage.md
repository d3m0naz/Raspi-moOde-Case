# Montage

Teile siehe [Stückliste](stueckliste.md). Ausrichtung im Gehäuse: Die **SD-Karten-Seite** des Pi zeigt zur Wand mit der Griffmulde, die **USB/RJ45-Seite** zur gegenüberliegenden Wand, die **GPIO-Leiste** zur Seite mit dem Schriftzug.

## 1. Distanzbolzen im Boden
1. Die 4 Distanzbolzen M2.5 × 15 mm innen auf die Bodenlöcher stellen.
2. Von unten je eine Schraube M2.5 × 6 (Linsenkopf) durch den Boden eindrehen. Die Köpfe verschwinden in den Senkungen.
3. Nur handfest anziehen, damit der Kunststoffboden nicht gequetscht wird.

## 2. Raspberry Pi einsetzen
1. Die microSD-Karte noch **nicht** einstecken, sie lässt sich später durch den Schlitz einschieben.
2. Den Pi von oben einsetzen. Die USB/RJ45-Buchsen enden kurz vor der Innenwand, der Pi liegt auf den 15-mm-Bolzen.
3. Die 4 Distanzbolzen M2.5 × 20 mm (Außen-/Innengewinde) von oben durch die Pi-Löcher in die 15-mm-Bolzen schrauben. Sie halten den Pi und tragen das DigiPi+.

## 3. DigiPi+ aufstecken
1. Das DigiPi+ auf die GPIO-Leiste des Pi stecken. Dabei auf die Ausrichtung nach Herstellerangaben achten.
2. Die Platine liegt auf den 20-mm-Bolzen. Toslink, Koax, HDMI und Strombuchse liegen jetzt zur Hälfte in den unteren Ausschnitten.
3. Das DigiPi+ **nicht** mit den mitgelieferten Schrauben befestigen. Das übernehmen die Deckelschrauben.

## 4. Deckel aufsetzen und verschrauben
1. Den Deckel aufsetzen. Die Lippe greift innen ins Unterteil, die Buchsen-Ausschnitte müssen über den Buchsen des DigiPi+ liegen.
2. Die 4 Schrauben M2.5 × 12 (Zylinderkopf) von oben in die Löcher neben den Lüftungsschlitzen stecken. Sie gehen durch die Säulen und das DigiPi+ in die 20-mm-Bolzen.
3. Mit langem 2-mm-Innensechskant **handfest** anziehen. Zu festes Anziehen biegt das DigiPi+ durch, weil die Säulen 0,2 mm über der Platine enden.

## 5. Inbetriebnahme
1. Die microSD-Karte (z. B. mit moOde audio) durch den Schlitz auf der SD-Seite einschieben.
2. Ausgang anschließen: Toslink, Koax oder I2S über HDMI.
3. Netzteil an den Micro-USB-Anschluss des Pi anschließen. PWR (rot) und ACT (grün) sind durch die Sichtlöcher auf der SD-Seite zu sehen.

In moOde das DigiPi+ als I2S-Gerät auswählen. Das Board basiert auf dem WM8804, den passenden Treiber nennt die Herstellerdokumentation.

## Demontage
Die 4 Deckelschrauben lösen und den Deckel abheben. Danach DigiPi+ abziehen, 20-mm-Bolzen lösen und den Pi herausnehmen.

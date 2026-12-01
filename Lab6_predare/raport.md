Raport Laborator 6

Lucrarea A
Mesajul cu straturi (A4): Mesajul NTM1OTU3NTk= a fost decodat din base64 si a rezultat 53595759 (care este hexazecimal).
Cheia XOR (A5): Cheia de un octet gasita este 128 (0x80). Mesajul decodat este: Un singur octet tine tot secretul... gaseste-l! FLAG{xor_un_octet}.
Parola sparta (A6): Hash-ul este de tip MD5 (32 caractere), iar parola gasita in dictionar este password.

Lucrarea B
Tipul real al fisierelor (B1): foto.jpg are semnatura reala jpeg (ffd8), iar ascuns.png este png.
Metadate si GPS (B3): Modelul aparatului este iPhone 13. Coordonatele GPS extrase sunt: Latitudine 47.01666 (N) si Longitudine 28.8575 (E).
Arhiva ascunsa (B4): Am extras arhiva ZIP de la octetul 782. Inauntru se afla fisierul secret.txt cu mesajul FLAG{ascuns_prin_carving}.
Mesajul LSB (B5-B6): Mesajul ascuns in pixeli si apoi dezvaluit este FLAG{ascuns_in_pixeli}.
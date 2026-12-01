Obie funkcje wykorzystują zewnętrzne dane/obiekty. Funkcja 'apply_discount_code' 
odwołuję się do słownika zawierającego poprawne kody rabatowe.
Funkcja 'send_receipt_ready' może wykorzystywać różne klasy.

Gdyby funkcja 'send_receipt_ready' zawsze samodzielnie tworzyła 'Console_Notifier'
to nie mogła by wykorzystać metod zawartych w innych klasach, np. InMemoryNotifier.send() pozwalającej na zapiwywanie wiadomości w pamięci.


Strategy - zmiana w działaniu algorytmu bez zmiany logiki algorytmu, jeden interfejs oferuje
wiele możliwych działań.

Dependency Injection - to nie funkcja decyduje o implementacji, implementacja jest wypierana
przy wywołaniu funkcji

Factory - funkcja/metoda decydująca o tym którą implementację wybrać

Adapter - pozwala tłumaczyć program o niezgodnym interfejsie tak aby pasował do już istniejącego kodu


Istniejąca logika nie wymagała zmian. Należało dodać jedną linię.
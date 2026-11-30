# Copilot-koodikatselmointi

### 1. Mitä huomioita Copilot teki koodistasi

Copilot löysi kaksi ongelmaa. Ensimmäisessä testien Copilot huomasi, että import-polussa saattoi olla ongelma. Toisessa `won_point()`-metodi vertaili pelaajan nimeä kovakoodattuun merkkijonoon `"player1"`.

### 2. Olivatko ehdotetut muutokset hyviä

Pelaajan nimeen liittyvä ehdotus oli hyvä, ja korjasin sen vertaamaan nimeä `self.player1_name`-muuttujaan. Import-polun ongelmaa en kuitenkaan saanut toistettua, sillä testit toimivat ilman muutoksia.

### 3. Kuinka hyödylliseksi koit Copilotin tekemän katselmoinnin

Katselmointi oli hyödyllinen, koska se löysi virheen, jota en itse olisi huomannut. Se auttoi myös tarkastelemaan koodia uudesta näkökulmasta.

### 4. Huomasiko Copilot jotain, minkä olisit itse jättänyt huomaamatta? Entä jäikö siltä jotain oleellista huomaamatta?

Kyllä, Copilot huomasi kovakoodatun pelaajanimen. En kuitenkaan pitänyt import-polun muutosta tarpeellisena omassa ympäristössäni.

### 5. Miltä Copilotin kommentit tuntuivat verrattuna siihen, että saman palautteen olisi antanut tiimikaveri? Mitä palautteen antamisessa kannattaa ottaa huomioon, kun katselmoijana on ihminen?

Copilotin kommentit olivat suoria ja keskittyivät tiettyihin koodikohtiin. Ihmiseltä saatu palaute voisi huomioida paremmin myös koodin kokonaisrakenteen ja suunnitteluratkaisut. Molemmista voi olla hyötyä, mutta ehdotukset kannattaa aina tarkistaa itse.
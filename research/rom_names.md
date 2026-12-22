# Noms et nombres tirés du jeu 3DS d'Inazuma Eleven 3

Généré par `research/scripts/extract_rom_data.py` depuis *Team Ogre Attacks!* (`CTR-P-AXGP`, D10). **Ne pas modifier à la main.** Noms officiels anglais et français (D12).

## Formats

| Fichier | Forme |
|---|---|
| `/archive_op.fa` (RomFS) | archive Level-5 `B123` : 628 dossiers, 19 504 fichiers (`level5.read_b123`, C7) |
| `<lang>/inazuma3_ogre/data_iz/logic/item.dat` | fiches brouillées de 44 octets (`level5.unscramble`, C8), n° = objet ; nom sur 29 octets, catégorie à l'octet 29, u16 à 30 = technique d'un manuel (hypothèse), u16 à 32 = prix (hypothèse) |
| `<lang>/…/logic/command.dat` / `.STR` | fiches de 36 octets, u16 à l'octet 24 = case du nom dans `command.STR` (cases de 32 octets) |
| `<lang>/…/logic/team.pkh` / `.pkb` | en-tête « PackNum », n° des équipes (u32) dès 0x30 ; fiches de 352 octets, nom sur 32 |
| `<lang>/…/logic/ShopName.dat` / `shop.dat` | une ligne par boutique ; 32 u16 (objets vendus) par boutique |
| `inazuma3_ogre/data_iz/script/treasurebox.dat` | u32 nombre de cases, puis cases de 16 octets dès 16 : 4 paires (u16 objet, u16 quantité) ; **identique au fichier de la ROM DS japonaise de The Ogre** (C9) |
| `<lang>/…/script/eve`, `evet`, `mch`, `mcht` ; `…/script/mr`, `mrobj` | paquets SSD du DS (`ssd.py`) ; textes non compressés ; `mr.pkh` a une autre forme (à comprendre, #5 / #7) |
| Texte | ASCII, accents français sur un octet (minuscules 0xB1–0xCF comme IE1, majuscules 0xD0–0xDF), apostrophe et quelques signes en Shift-JIS (0x8166 « ’ »), restes japonais en Shift-JIS |

## Débuts de chapitre

Source : `inazuma3_ogre/data_iz/EVENTINFO.TXT` (libellés japonais).

| Script | Libellé |
|---|---|
| eve31010000 | １章 |
| eve31020000 | ２章 |
| eve31030000 | ３章 |
| eve31040000 | ４章 |
| eve31050000 | ５章 |
| eve31060000 | ６章 |
| eve31070000 | ７章 |
| eve31080000 | ８章 |
| eve31090000 | ９章 |
| eve31100000 | １０章 |
| eve31110000 | １１章 |
| eve31120000 | プロローグ |

## Objets

Source : `item.dat` (en, fr). 825 objets nommés.

| N° | Catégorie | Prix | Anglais | Français | Technique (manuel) |
|---|---|---|---|---|---|
| 1 | boisson | 20 | Mineral water | Eau minérale |  |
| 2 | boisson | 45 | Sports drink | Boisson de sport |  |
| 3 | boisson | 100 | Super water | Cocktail vitaminé |  |
| 4 | boisson | 200 | Special drink | Boisson spéciale |  |
| 9 | boisson | 10 | Milk | Lait |  |
| 11 | barre | 35 | Cookie bar | Barre de céréales |  |
| 12 | barre | 95 | Stamina bar | Barre énergétique |  |
| 13 | barre | 190 | Hyper bar | Super tablette |  |
| 14 | barre | 380 | Special bar | Barre vitaminée |  |
| 16 | barre | 10 | Rice ball | Boulette de riz |  |
| 20 | nourriture | 250 | Noodles | Nouilles |  |
| 21 | nourriture | 500 | Fine veggies | Brochette |  |
| 31 | objet de l'histoire | 0 | Map of Osaka | Carte d’Osaka |  |
| 32 | objet de l'histoire | 300 | Map of Naniwa Land | Carte d’Osaka Land |  |
| 33 | objet de l'histoire | 0 | Map of Nara | Carte de Nara |  |
| 34 | objet de l'histoire | 0 | Map of Okinawa | Carte d’Okinawa |  |
| 35 | objet de l'histoire | 700 | Map of Fukuoka | Carte de Fukuoka |  |
| 36 | objet de l'histoire | 200 | Warriors’ Pride | Fierté du guerrier |  |
| 37 | objet de l'histoire | 200 | Memories of Asia | Souvenirs d’Asie |  |
| 38 | objet de l'histoire | 0 | Royal Redux Ticket | Ticket Nouv. Roy. Ac. |  |
| 39 | objet de l'histoire | 3500 | Zeus Ticket | Ticket Zeus |  |
| 40 | objet de l'histoire | 6000 | Fallen Zeus Ticket | Ticket Ultra Zeus |  |
| 41 | objet de l'histoire | 0 | Gemini Ticket | Ticket Gemini |  |
| 42 | objet de l'histoire | 0 | Epsilon Ticket | Ticket Epsilon |  |
| 43 | objet de l'histoire | 200 | Advanced Epsilon Ticket | Ticket Epsilon + |  |
| 44 | objet de l'histoire | 7500 | Genesis Ticket | Ticket Genesis |  |
| 45 | objet de l'histoire | 0 | Ticket from the Future | Ticket du futur |  |
| 47 | objet de l'histoire | 3000 | Ticket of Darkness | Ticket des ténèbres |  |
| 48 | objet de l'histoire | 0 | Concert Ticket | Ticket de concert |  |
| 49 | objet de l'histoire | 0 | Inazuma Ticket | Ticket Inazuma |  |
| 50 | objet de l'histoire | 10000 | Allstars Ticket | Ticket Sélection |  |
| 51 | objet de l'histoire | 0 | Card Ticket | Ticket Cartes |  |
| 52 | objet de l'histoire | 0 | Final Notebook Vol. 1 | Dernier cahier （t. 1） |  |
| 53 | objet de l'histoire | 0 | Final Notebook Vol. 2 | Dernier cahier （t. 2） |  |
| 54 | objet de l'histoire | 0 | Final Notebook Vol. 3 | Dernier cahier （t. 3） |  |
| 55 | objet de l'histoire | 0 | Final Notebook Vol. 4 | Dernier cahier （t. 4） |  |
| 56 | objet de l'histoire | 0 | Final Notebook Vol. 5 | Dernier cahier （t. 5） |  |
| 57 | objet de l'histoire | 0 | Final Notebook Vol. 6 | Dernier cahier （t. 6） |  |
| 58 | objet de l'histoire | 0 | Final Notebook Vol. 7 | Dernier cahier （t. 7） |  |
| 59 | objet de l'histoire | 0 | Final Notebook Vol. 8 | Dernier cahier （t. 8） |  |
| 60 | objet de l'histoire | 0 | Final Notebook Vol. 9 | Dernier cahier （t. 9） |  |
| 61 | objet de l'histoire | 0 | Final Notebook Vol. 10 | Dernier cahier （t. 10） |  |
| 62 | objet de l'histoire | 0 | Final Notebook Vol. 11 | Dernier cahier （t. 11） |  |
| 63 | objet de l'histoire | 0 | Canon’s communicator | Transmetteur de Canon |  |
| 77 | objet clé | 6000 | Club room key | Clé du local du club |  |
| 78 | objet clé | 0 | Gym key | Clé du gymnase |  |
| 79 | objet clé | 6000 | Sweet shop key | Clé de la confiserie |  |
| 80 | objet clé | 0 | Laboratory key | Clé du laboratoire |  |
| 84 | objet clé | 0 | Canon’s house key | Clé maison Canon |  |
| 85 | objet clé | 0 | Tunnel key | Clé du tunnel |  |
| 86 | objet clé | 0 | Key of Legends | Clé des légendes |  |
| 87 | objet clé | 0 | Additional proof | Preuve supplémentaire |  |
| 88 | objet clé | 0 | Incriminating evidence | Preuves |  |
| 89 | objet clé | 0 | Quagmire’s move manuals | Manuscrits de Quagmire |  |
| 90 | objet clé | 0 | Healing herb | Herbes médicinales |  |
| 91 | objet clé | 0 | Shadow lizard | Shadosaurus cimmerii |  |
| 96 | objet clé | 0 | Old pin badge | Vieux badge |  |
| 97 | objet clé | 10 | Red token | Jeton rouge |  |
| 98 | objet clé | 10 | Blue token | Jeton bleu |  |
| 99 | objet clé | 10 | Yellow token | Jeton jaune |  |
| 101 | maillot | 0 | Raimon kit | Maillot Raimon |  |
| 102 | maillot | 0 | Royal Academy kit | Maillot Royal Aca. |  |
| 103 | maillot | 0 | Occult kit | Maillot Occulte |  |
| 104 | maillot | 0 | Wild kit | Maillot Wild |  |
| 105 | maillot | 0 | Brainwashing kit | Maillot Cybertech |  |
| 106 | maillot | 0 | Otaku kit | Maillot Otaku |  |
| 107 | maillot | 0 | Shuriken kit | Maillot Shuriken |  |
| 108 | maillot | 0 | Farm kit | Maillot Terria |  |
| 109 | maillot | 0 | Kirkwood kit | Maillot Kirkwood |  |
| 110 | maillot | 0 | Zeus kit | Maillot Zeus |  |
| 111 | maillot | 0 | Kids kit | Maillot Inazuma KFT |  |
| 112 | maillot | 0 | Umbrella kit | Maillot Umbrella |  |
| 113 | maillot | 0 | Street Sally’s kit | Maillot S. Sally’s |  |
| 114 | maillot | 0 | Classic kit | Maillot de vétéran |  |
| 115 | maillot | 2000 | Chaos kit | Maillot Chaos |  |
| 116 | maillot | 0 | Rain kit | Maillot de la pluie |  |
| 117 | maillot | 0 | Horizon kit | Maillot horizon |  |
| 118 | maillot | 0 | Ocean kit | Maillot du large |  |
| 119 | maillot | 0 | Techno kit | Maillot disco |  |
| 120 | maillot | 0 | Stripe kit v2 | Maillot rayé 2 |  |
| 121 | maillot | 0 | Tricolour kit | Maillot tricolore |  |
| 122 | maillot | 0 | Flattering kit | Maillot flatteur |  |
| 123 | maillot | 0 | Multi-purpose kit | Maillot multiusage |  |
| 125 | maillot | 0 | Fang kit | Maillot croc |  |
| 126 | maillot | 0 | Calm kit | Maillot zen |  |
| 127 | maillot | 0 | Wannabe kit | Maillot de l’ambition |  |
| 128 | maillot | 0 | Sunset kit | Maillot crépuscule |  |
| 130 | maillot | 0 | Zebra kit | Maillot zébré |  |
| 132 | maillot | 0 | Gentleman’s kit | Maillot de gentleman |  |
| 133 | maillot | 0 | Three star kit | Maillot 3 étoiles |  |
| 134 | maillot | 0 | Princely kit | Maillot top-modèle |  |
| 135 | maillot | 0 | V sign kit | Maillot en ”V” |  |
| 136 | maillot | 0 | Kung fu kit | Maillot de kung-fu |  |
| 137 | maillot | 0 | Symmetry kit | Maillot symétrique |  |
| 138 | maillot | 0 | Canny kit | Maillot de ruse |  |
| 139 | maillot | 0 | Refined kit | Maillot altier |  |
| 140 | maillot | 0 | Flame kit | Maillot de feu |  |
| 142 | maillot | 0 | Apostles kit | Maillot Mess. du ciel |  |
| 151 | crampons | 0 | Raimon boots | Crampons Raimon |  |
| 152 | crampons | 600 | Royal boots | Cram. Royal Academy |  |
| 153 | crampons | 100 | Black magic boots | Crampons Occulte |  |
| 154 | crampons | 120 | Wild boots | Crampons Wild |  |
| 155 | crampons | 180 | Hypno boots | Crampons Cybertech |  |
| 156 | crampons | 100 | Otaku boots | Crampons Otaku |  |
| 157 | crampons | 600 | Ninja boots | Crampons Shuriken |  |
| 158 | crampons | 800 | Farm boots | Crampons Terria |  |
| 159 | crampons | 1600 | Kirkwood boots | Crampons Kirkwood |  |
| 160 | crampons | 1600 | Divine boots | Crampons Zeus |  |
| 161 | crampons | 120 | Kids boots | Crampons Inazuma KFT |  |
| 162 | crampons | 120 | Umbrella boots | Crampons Umbrella |  |
| 163 | crampons | 180 | Sally’s boots | Cram. Street Sally’s |  |
| 164 | crampons | 0 | Classic boots | Crampons de vétéran |  |
| 165 | crampons | 1200 | Prestige boots | Crampons de passion |  |
| 166 | crampons | 800 | Victory boots | Crampons de victoire |  |
| 167 | crampons | 1200 | Falcon shoes | Crampons de 7 lieues |  |
| 168 | crampons | 5000 | Piranha boots | Crampons piranha |  |
| 169 | crampons | 20000 | Inazuma boots | Crampons d’Inazuma |  |
| 170 | crampons | 5000 | Fighter boots | Crampons de guerrier |  |
| 171 | crampons | 180 | Youth boots | Crampons de jouvence |  |
| 172 | crampons | 600 | Smart boots | Crampons tendance |  |
| 174 | manuel | 2600 | Tiger Drive | Frappe du tigre | Tiger Drive |
| 175 | crampons | 800 | Winged boots | Crampons ailés |  |
| 176 | manuel | 10000 | Excalibur | Excalibur | Excalibur |
| 177 | crampons | 250 | Graft boots | Crampons de ténacité |  |
| 178 | manuel | 3600 | Hellfire | Flammes infernales | Hellfire |
| 179 | manuel | 3600 | The Typhoon | Le typhon | The Typhoon |
| 180 | manuel | 4200 | Whirlwind Drop | Tourbillon trampoline | Whirlwind Drop |
| 182 | crampons | 0 | Formal shoes | Chaussures noires |  |
| 183 | manuel | 4200 | Thunder Beast | Bête du tonnerre | Thunder Beast |
| 184 | crampons | 0 | F-Alius | Alius Academy |  |
| 185 | crampons | 2000 | Lightning boots | Crampons du tonnerre |  |
| 186 | crampons | 2000 | Brainy boots | Cram. matière grise |  |
| 187 | crampons | 2000 | Soul boots | Crampons spirituels |  |
| 188 | crampons | 2000 | Growth boots | Cram. de croissance |  |
| 189 | crampons | 2000 | Pep boots | Cram. de véhémence |  |
| 190 | crampons | 2000 | Motivator boots | Cram. de motivation |  |
| 191 | crampons | 400 | Breeze boots | Crampons de la brise |  |
| 192 | crampons | 400 | Arrow boots | Crampons fléchés |  |
| 193 | crampons | 600 | Feather boots | Crampons à plumes |  |
| 194 | crampons | 800 | Bullet boots | Crampons fusée |  |
| 195 | manuel | 12000 | Tiger Storm | Tempête du tigre | Tiger Storm |
| 196 | manuel | 10000 | Dragon Slayer | Mégadragon | Dragon Slayer |
| 197 | manuel | 10000 | Gladius Arch | Cercle d’épées | Gladius Arch |
| 198 | manuel | 16000 | Emperor Penguin No. 3 | Manchot empereur n° 3 | Emperor Penguin No. 3 |
| 199 | manuel | 16000 | Grand Fenrir | Grand Fenrir | Grand Fenrir |
| 200 | manuel | 10000 | Odin Sword | Épée d’Odin | Odin Sword |
| 201 | gants | 100 | Raimon gloves | Gants Raimon |  |
| 202 | gants | 600 | Royal gloves | Gants Royal Academy |  |
| 203 | gants | 120 | Black magic gloves | Gants Occulte |  |
| 204 | gants | 120 | Wild gloves | Gants Wild |  |
| 205 | gants | 180 | Hypno gloves | Gants Cybertech |  |
| 206 | gants | 100 | Otaku gloves | Gants Otaku |  |
| 207 | gants | 600 | Ninja gloves | Gants Shuriken |  |
| 208 | gants | 800 | Farm gloves | Gants Terria |  |
| 209 | gants | 1600 | Kirkwood gloves | Gants Kirkwood |  |
| 210 | gants | 1600 | Divine gloves | Gants Zeus |  |
| 211 | gants | 120 | Kids gloves | Gants Inazuma KFT |  |
| 212 | gants | 120 | Umbrella gloves | Gants Umbrella |  |
| 213 | gants | 180 | Sally’s gloves | Gants Street Sally’s |  |
| 214 | manuel | 12000 | Heavenly Drive | Éclat divin | Heavenly Drive |
| 215 | gants | 120 | Youth gloves | Gants de jouvence |  |
| 216 | gants | 400 | Memento gloves | Gants du souvenir |  |
| 217 | manuel | 10000 | Samba Strike | Tir samba | Samba Strike |
| 218 | manuel | 12000 | The Dawn | Tir de la genèse | The Dawn |
| 219 | gants | 4400 | Inazuma gloves | Gants d’Inazuma |  |
| 220 | gants | 180 | Victory gloves | Gants de victoire |  |
| 221 | gants | 1200 | Prestige gloves | Gants de passion |  |
| 222 | manuel | 18000 | Big Bang | Big Bang | Big Bang |
| 223 | manuel | 12000 | The Hurricane | Ouragan | The Hurricane |
| 224 | manuel | 2600 | Megalodon | Mégalodon | Megalodon |
| 225 | manuel | 3200 | Paladin Strike | Attaque du paladin | Paladin Strike |
| 228 | manuel | 3200 | Gunshot | Boulet de canon | Gunshot |
| 229 | manuel | 10000 | Fireball Screw | Tourbillon de feu | Fireball Screw |
| 230 | manuel | 3200 | Mirage Shot | Tir mirage | Mirage Shot |
| 232 | manuel | 4200 | Pegasus Shot | Tir pégase | Pegasus Shot |
| 233 | manuel | 12000 | Unicorn Boost | Tir de la licorne | Unicorn Boost |
| 234 | manuel | 18000 | Jet Stream | Ouragan Inazuma | Jet Stream |
| 235 | manuel | 16000 | Grand Fire | Feu tout-puissant | Grand Fire |
| 236 | manuel | 16000 | Brave Shot | Tir vaillant | Brave Shot |
| 237 | manuel | 18000 | Chaos Break | Tir chaotique | Chaos Break |
| 238 | manuel | 4200 | Astro Gate | Portail astral | Astro Gate |
| 239 | manuel | 12000 | Double Jaw | Mâchoires doubles | Double Jaw |
| 240 | manuel | 3200 | Eiffel Tower | Tir Eiffel | Eiffel Tower |
| 241 | bracelet | 200 | Health bracelet | Bracelet solide |  |
| 242 | manuel | 4200 | Slingshot | Lance-pierre | Slingshot |
| 243 | manuel | 3200 | Sweet Deal | Carte-attaque | Sweet Deal |
| 244 | bracelet | 650 | Muscle bracelet | Bracelet de force |  |
| 245 | manuel | 12000 | Emperor Penguin X | Manchot empereur X | Emperor Penguin X |
| 246 | bracelet | 100 | Dirty bracelet | Bracelet sale |  |
| 247 | bracelet | 650 | Flame bracelet | Bracelet enflammé |  |
| 248 | manuel | 2600 | Remote Combustion | Tir téléguidé | Remote Combustion |
| 249 | manuel | 18000 | X-Blast | Rayon X | X Blast |
| 250 | bracelet | 1600 | Lucky bracelet | Bracelet du bonheur |  |
| 251 | bracelet | 200 | Youth bracelet | Bracelet de jouvence |  |
| 252 | manuel | 10000 | Almighty Cannon | Canon céleste | Almighty Cannon |
| 253 | bracelet | 1200 | Victory bracelet | Bracelet de victoire |  |
| 254 | bracelet | 3000 | Inazuma bracelet | Bracelet d’Inazuma |  |
| 255 | manuel | 12000 | Dark Matter | Matière noire | Dark Matter |
| 256 | manuel | 18000 | Shadow Ray | Rayon noir | Shadow Ray |
| 257 | bracelet | 850 | Wish bracelet | Bracelet d’espoir |  |
| 258 | bracelet | 2200 | Fervour bracelet | Bracelet costaud |  |
| 259 | bracelet | 0 | Plain bracelet | Bracelet sobre |  |
| 260 | bracelet | 0 | Flashy bracelet | Bracelet clinquant |  |
| 261 | bracelet | 0 | Gaudy bracelet | Bracelet voyant |  |
| 262 | manuel | 12000 | Maximum Fire | Brasier absolu | Maximum Fire |
| 263 | manuel | 14000 | Prime Legend | Légende suprême | Prime Legend |
| 264 | manuel | 10000 | Doom Rain | Pluie des ténèbres | Doom Rain |
| 265 | pendentif | 0 | Promise pendant | Pendentif du serment |  |
| 266 | manuel | 3600 | Dimensional Hand | Main dimensionnelle | Dimensional Hand |
| 267 | manuel | 10000 | Hammer of Fury | Poing de la colère | Hammer of Fury |
| 268 | manuel | 14000 | Soul Hand | Main de l’âme | Soul Hand |
| 269 | manuel | 3200 | God Hand X | Main céleste X | God Hand X |
| 270 | manuel | 14000 | Fiend Hand | Mains du colosse | Fiend Hand |
| 271 | manuel | 12000 | God Catch | Arrêt céleste | God Catch |
| 272 | manuel | 2600 | Storm Rider | Tempête de sable | Storm Rider |
| 273 | manuel | 3200 | Flash Upper | Uppercut foudroyant | Flash Upper |
| 274 | manuel | 2600 | Nitro Slap | Paumes explosives | Nitro Slap |
| 275 | manuel | 1800 | Barrier Reef | Grande barrière de corail | Barrier Reef |
| 276 | manuel | 3600 | Giant Spider | Mégaraignée | Giant Spider |
| 277 | manuel | 1800 | Galatyn | Épée défensive | Galatyn |
| 278 | manuel | 2600 | Colosseum Guard | Garde du Colisée | Colosseum Guard |
| 279 | manuel | 10000 | Million Hands | Mur de mains | Million Hands |
| 280 | manuel | 3200 | Capoeira Grab | Arrêt capoeira | Capoeira Grab |
| 281 | manuel | 1800 | The Stinger | Coup d’estoc | The Stinger |
| 282 | manuel | 2200 | Shot Trap | Piège laser | Shot Trap |
| 283 | manuel | 2600 | Card Protector | Barrière d’atouts | Card Protector |
| 284 | manuel | 14000 | High Voltage | Haute tension | High Voltage |
| 285 | manuel | 14000 | Omega Hand | Main Oméga | Omega Hand |
| 286 | manuel | 3600 | Electrap | Piège électrique | Electrap |
| 287 | manuel | 14000 | Celestial Zone | Zone sacrée | Celestial Zone |
| 288 | manuel | 14000 | The End | La fin | The End |
| 291 | manuel | 1800 | Dark Tornado | Tornade noire | Dark Tornado |
| 292 | manuel | 2200 | Clone Faker | Détriplement | Clone Faker |
| 293 | manuel | 200 | Flurry Dash | Dribble rafale | Flurry Dash |
| 294 | manuel | 200 | Whirlwind Twister | Tourbillon | Whirlwind Twister |
| 295 | manuel | 600 | Illusion Ball | Ballon illusoire | Illusion Ball |
| 296 | manuel | 200 | Dash Accelerator | Accélération | Dash Accelerator |
| 297 | manuel | 3200 | Rolling Hell | Roue combinée | Rolling Hell |
| 298 | manuel | 800 | Heat Tackle | Charge enflammée | Heat Tackle |
| 299 | manuel | 800 | Zigzag Spark | Électrocution | Zigzag Spark |
| 300 | manuel | 200 | Rodeo Clown | Clown acrobate | Rodeo Clown |
| 301 | manuel | 200 | Black Magic | Malédiction | Black Magic |
| 302 | manuel | 600 | Super Armadillo | Tatou géant | Super Armadillo |
| 303 | manuel | 400 | Poison Fog | Nuage de poison | Poison Fog |
| 304 | manuel | 600 | Attack Scan | Scanner attaque | Attack Scan |
| 305 | manuel | 800 | Bewildered | Confusion | Bewildered |
| 306 | manuel | 10000 | Boost Glider | Tête chercheuse | Boost Glider |
| 307 | manuel | 1000 | Afterimage | Holo-dribble | Afterimage |
| 308 | manuel | 1200 | Mole Fake | Feinte de la taupe | Mole Fake |
| 309 | manuel | 1400 | Whirlwind Cut | Esprit du vent | Whirlwind Cut |
| 310 | manuel | 200 | Monkey Turn | Pirouette du singe | Monkey Turn |
| 311 | manuel | 3600 | Heaven’s Time | Instant céleste | Heaven’s Time |
| 312 | manuel | 1600 | Breakthrough | Passage en force | Breakthrough |
| 313 | manuel | 3200 | Dash Storm | Attaque tempête | Dash Storm |
| 314 | manuel | 600 | Moonsault | Salto lunaire | Moonsault |
| 315 | manuel | 200 | Magic | Disparition | Magic |
| 321 | manuel | 1000 | The Wall | Le mur | The Wall |
| 322 | manuel | 800 | Baby Dragon | Tir du dragon noir | Baby Dragon |
| 323 | manuel | 600 | Killer Slide | Tacle de la mort | Killer Slide |
| 324 | manuel | 200 | Coil Turn | Spirale de défense | Coil Turn |
| 325 | manuel | 1200 | Earthquake | Séisme | Earthquake |
| 326 | manuel | 200 | Quick Draw | Subtilisation | Quick Draw |
| 327 | manuel | 1200 | Spider Web | Toile d’araignée | Spider Web |
| 328 | manuel | 1800 | Cyclone | Cyclone | Cyclone |
| 329 | manuel | 1000 | Fake Ball | Balle factice | Fake Ball |
| 330 | manuel | 1800 | Shadow Stitch | Ombre furtive | Shadow Stitch |
| 331 | manuel | 200 | Sumo Stomp | Sumo-secousse | Sumo Stomp |
| 332 | manuel | 400 | Horn Train | Taureau furieux | Horn Train |
| 333 | manuel | 10000 | Hurricane Arrows | Flèche ouragan | Hurricane Arrows |
| 334 | manuel | 1200 | Spinning Cut | Scie circulaire | Spinning Cut |
| 335 | manuel | 600 | Defence Scan | Scanner défense | Defence Scan |
| 336 | manuel | 400 | Ghost Pull | Spectre vengeur | Ghost Pull |
| 337 | manuel | 200 | Doppelganger | Sosie | Doppelganger |
| 338 | manuel | 10000 | Bamboo Pattern | Danse du bambou | Bamboo Pattern |
| 339 | manuel | 3800 | Harvest | Fauchage | Harvest |
| 340 | manuel | 2800 | Divine Stamp | Pied céleste | Divine Stamp |
| 341 | manuel | 2600 | Mega Quake | Méga séisme | Mega Quake |
| 342 | manuel | 600 | Blade Attack | Lame sismique | Blade Attack |
| 343 | manuel | 800 | About Face | Contournement | About Face |
| 344 | manuel | 1400 | Blazing Knuckle | Poing explosif | Blazing Knuckle |
| 345 | manuel | 1200 | Majin The Hand | Main magique | Majin The Hand |
| 346 | manuel | 10000 | Fire Rooster | Oiseau de feu | Fire Rooster |
| 347 | manuel | 10000 | Inazuma Break | Éclair pulvérisant | Inazuma Break |
| 348 | manuel | 16000 | The Galaxy | Tir galactique | The Galaxy |
| 349 | manuel | 10000 | Emperor Penguin No. 2 | Manchot empereur n° 2 | Emperor Penguin No. 2 |
| 350 | manuel | 10000 | The Phoenix | Phénix | The Phoenix |
| 351 | manuel | 2200 | Inazuma Drop | Trampoline du tonnerre | Inazuma Drop |
| 352 | manuel | 1000 | Dragon Crash | Choc du dragon | Dragon Crash |
| 353 | manuel | 2200 | Twin Boost | Tir puissance 2 | Twin Boost |
| 354 | manuel | 800 | Fire Tornado | Tornade de feu | Fire Tornado |
| 355 | manuel | 600 | Wrath Shot | Tir fatal | Wrath Shot |
| 356 | manuel | 2600 | Inazuma-1 | Foudre | Inazuma-1 |
| 357 | manuel | 400 | Grenade Shot | Tir grenade | Grenade Shot |
| 358 | manuel | 10000 | Death Zone | Triangle de la mort | Death Zone |
| 359 | manuel | 600 | Phantom Shot | Tir fantôme | Phantom Shot |
| 360 | manuel | 1800 | Hawk Shot | Tir du faucon | Hawk Shot |
| 361 | manuel | 600 | Meteor Attack | Tir météore | Meteor Attack |
| 362 | manuel | 400 | Snake Shot | Souffle du serpent | Snake Shot |
| 363 | manuel | 400 | Spinning Shot | Tir hélicoptère | Spinning Shot |
| 364 | manuel | 600 | Comet Shot | Tir comète | Comet Shot |
| 365 | manuel | 400 | Rolling Kick | Frappe rotative | Rolling Kick |
| 366 | manuel | 3600 | Clone Shot | Tir puissance 3 | Clone Shot |
| 367 | manuel | 1400 | Dynamite Shot | Tir dynamite | Dynamite Shot |
| 368 | manuel | 800 | Patriot Shot | Tir de barrage | Patriot Shot |
| 369 | manuel | 400 | Spiral Shot | Tir en spirale | Spiral Shot |
| 370 | manuel | 800 | Freeze Shot | Tir glacial | Freeze Shot |
| 371 | manuel | 1000 | Cross Drive | Shoot en croix | Cross Drive |
| 372 | manuel | 600 | Teleport Shot | Portique mystère | Teleport Shot |
| 373 | manuel | 400 | Psycho Shot | Tir psychique | Psycho Shot |
| 374 | manuel | 600 | Condor Dive | Attaque du condor | Condor Dive |
| 375 | manuel | 1000 | Run Ball Run | Super rotation | Run Ball Run |
| 376 | manuel | 10000 | Triangle Z | Triangle Z | Triangle Z |
| 377 | manuel | 1800 | Utter Gutsiness Bat | Batte toute-puissante | Utter Gutsiness Bat |
| 378 | manuel | 2600 | Reflect Buster | Tir ricochets | Reflect Buster |
| 379 | manuel | 1400 | Kung Fu Header | Tête kung-fu | Kung Fu Header |
| 380 | manuel | 1800 | Shine Drive | Tir aveuglant | Shine Drive |
| 381 | manuel | 3600 | Divine Arrows | Flèche céleste | Divine Arrows |
| 382 | manuel | 1400 | Back Tornado | Tornade inversée | Back Tornado |
| 383 | manuel | 400 | Tarzan Kick | Saut de Tarzan | Tarzan Kick |
| 384 | manuel | 10000 | God Knows | Savoir suprême | God Knows |
| 385 | manuel | 3600 | Dragon Tornado | Tornade du dragon | Dragon Tornado |
| 386 | manuel | 600 | Dirt Ball | Balle de terre | Dirt Ball |
| 387 | manuel | 2600 | Tsunami Wall | Muraille tsunami | Tsunami Wall |
| 388 | manuel | 400 | Tornado Catch | Arrêt tourbillon | Tornado Catch |
| 389 | manuel | 400 | God Hand | Main céleste | God Hand |
| 390 | manuel | 600 | Power Shield | Bouclier d’énergie | Power Shield |
| 391 | manuel | 200 | Fireball Knuckle | Poing ardent | Fireball Knuckle |
| 392 | manuel | 1000 | Shot Pocket | Protecto-bulle | Shot Pocket |
| 393 | manuel | 400 | Warp Space | Distorsion | Warp Space |
| 394 | manuel | 2200 | Counter Strike | Contre-attaque | Counter Strike |
| 395 | manuel | 1200 | Sliding Goal | Cible mouvante | Sliding Goal |
| 396 | manuel | 3600 | Triple Defence | Triple défense | Triple Defence |
| 397 | manuel | 200 | Pressure Punch | Sentinelle | Pressure Punch |
| 398 | manuel | 200 | Toughness Block | Blocage de force | Toughness Block |
| 399 | manuel | 1200 | Full Power Shield | Bouclier énerg. tot. | Full Power Shield |
| 400 | manuel | 200 | Wood Chopper | Hache du bûcheron | Wood Chopper |
| 401 | manuel | 1200 | Whirlwind | Tornades | Whirlwind |
| 402 | manuel | 600 | Rocket Kobushi | Blocage fusée | Rocket Kobushi |
| 403 | manuel | 600 | Wild Claw | Griffes bestiales | Wild Claw |
| 404 | manuel | 4200 | Gigant Wall | Muraille géante | Gigant Wall |
| 405 | manuel | 600 | Mistral | Bourrasque | Mistral |
| 406 | manuel | 200 | Killer Blade | Lame gardienne | Killer Blade |
| 407 | manuel | 10000 | Infinite Wall | Muraille infinie | Infinite Wall |
| 408 | manuel | 10000 | Field of Force | Champ d’énergie | Field of Force |
| 409 | manuel | 1000 | Kangaroo Kick | Frappe kangourou | Kangaroo Kick |
| 410 | manuel | 1200 | Abaddon Drop | Talon infernal | Abaddon Drop |
| 411 | manuel | 1800 | Bewilder Blast | Dribble explosif | Bewilder Blast |
| 412 | manuel | 10000 | The Ikaros | Icare | The Ikaros |
| 413 | manuel | 1000 | Nightmare Trap | Attrape-rêves |  |
| 414 | manuel | 4200 | Wind God’s Dance | Danse d’Éole | Wind God’s Dance |
| 415 | manuel | 2600 | Card Slap | Carte surprise | Card Slap |
| 416 | manuel | 3200 | Matador Feint | Esquive du torero | Matador Feint |
| 417 | manuel | 10000 | Super Elastico | Super Elastico | Super Elastico |
| 418 | manuel | 2600 | Echo Ball | Dribble strident | Echo Ball |
| 419 | manuel | 2600 | Liar Shot | Tir menteur | Liar Shot |
| 420 | manuel | 10000 | Air Ride | Planche volante | Air Ride |
| 421 | manuel | 10000 | Breakthrough 3 | Passage en force 3 | Breakthrough 3 |
| 422 | manuel | 1800 | Dog Run | Ballon furtif | Dog Run |
| 423 | manuel | 3200 | Sub-Terfuge | Sous-marin | Sub-Terfuge |
| 424 | manuel | 2600 | Ultra Moon | Mégalune | Ultra Moon |
| 425 | manuel | 10000 | Angel Ball | Ballon angélique | Angel Ball |
| 426 | manuel | 10000 | Devil Ball | Ballon diabolique | Devil Ball |
| 427 | manuel | 12000 | Clone Death Zone | Tri. de la mort puiss. 3 | Clone Death Zone |
| 428 | manuel | 4200 | Diabolical Cut | Barrière endiablée | Diabolical Cut |
| 429 | manuel | 3200 | Snow Angel | Ange des neiges | Snow Angel |
| 430 | manuel | 4200 | Barbarian Shield | Muraille barbare | Barbarian Shield |
| 431 | manuel | 10000 | Ground Quake | Choc sismique | Ground Quake |
| 432 | manuel | 1400 | Desert Blast | Tempête du désert | Desert Blast |
| 433 | manuel | 2600 | Am-Bush | Embuscade | Am-Bush |
| 434 | manuel | 1400 | Gravestone | Pierre tombale | Gravestone |
| 435 | manuel | 1200 | Racing Flame | Balayette enflammée | Racing Flame |
| 436 | manuel | 2600 | Iron Wall | Mur de fer | Iron Wall |
| 437 | manuel | 1800 | Power Charge | Charge de puissance | Power Charge |
| 438 | manuel | 2600 | Vac Attack | Aspir-attaque | Vac Attack |
| 439 | manuel | 1400 | Yo-Yo Ball | Dribble yoyo | Yo-Yo Ball |
| 440 | manuel | 2200 | Rolling Slide | Tacle acrobate | Rolling Slide |
| 441 | manuel | 12000 | Clone Penguin | Manchot puissance 3 | Clone Penguin |
| 442 | manuel | 2200 | Stone Prison | Prison de pierre | Stone Prison |
| 443 | manuel | 10000 | The Mountain | La montagne | The Mountain |
| 444 | manuel | 1400 | Zigzag Flame | Zigzag de feu | Zigzag Flame |
| 445 | manuel | 10000 | Heaven’s Ascent | Montée céleste | Heaven’s Ascent |
| 446 | manuel | 10000 | Hell’s Descent | Chute infernale | Hell’s Descent |
| 450 | formation offensive | 0 | F-Basic | Basique |  |
| 451 | formation offensive | 0 | F-Death Zone | Triangle de la mort |  |
| 452 | formation offensive | 0 | F-Ghost Dance | Gigue fantôme |  |
| 453 | formation offensive | 0 | F-Wild Park | Parc animalier |  |
| 454 | formation offensive | 0 | F-442 Grid | Grille 4-4-2 |  |
| 455 | formation offensive | 0 | F-Super Star 5 | Superstar n° 5 |  |
| 456 | formation offensive | 0 | F-Crane Wings | Ailes de grue |  |
| 457 | formation offensive | 0 | F-Infinite Wall | Muraille infinie |  |
| 458 | formation offensive | 0 | F-Free March | Marche Murdock |  |
| 459 | formation offensive | 0 | F-Heaven’s Gate | Portes d’Éden |  |
| 460 | formation offensive | 0 | F-Phalanx | Phalange |  |
| 463 | formation offensive | 0 | F-Butterfly | Papillon |  |
| 464 | formation offensive | 0 | F-Dot Prison | Pointillé |  |
| 466 | formation offensive | 0 | F-Bow & Arrow | Arc et flèche |  |
| 468 | formation offensive | 0 | F-Midfield Block | Bloc central |  |
| 469 | formation offensive | 0 | F-Phoenix | Phénix |  |
| 474 | formation défensive | 0 | B-Basic | Basique |  |
| 475 | formation défensive | 0 | B-Flat Back | Fond plat |  |
| 476 | formation défensive | 0 | B-Attack | Attaque |  |
| 477 | formation défensive | 0 | B-Breakthrough | Percée |  |
| 478 | formation défensive | 0 | B-Pressure | Pressing |  |
| 479 | formation défensive | 0 | B-Slash | Diagonale |  |
| 480 | formation défensive | 0 | B-Right wing | Aile droite |  |
| 481 | formation défensive | 0 | B-Train | Train |  |
| 482 | formation défensive | 0 | B-Triangle | Triangle |  |
| 483 | formation défensive | 0 | B-Lance | Pointe |  |
| 485 | formation offensive | 0 | F-Gemini | T. des Gémeaux |  |
| 486 | formation offensive | 0 | F-Epsilon | Epsilon |  |
| 487 | formation offensive | 0 | F-Genesis | Genesis |  |
| 488 | formation offensive | 0 | F-Dark Emperors | Empereurs noirs |  |
| 489 | formation offensive | 0 | F-Aegis | Égide |  |
| 490 | formation offensive | 0 | F-Double Dog | Double gardiens |  |
| 491 | formation offensive | 0 | F-Three Top | Trio offensif |  |
| 492 | formation offensive | 0 | F-Death Zone 2 | Tri. de la mort 2 |  |
| 493 | formation offensive | 0 | F-Big Waves | Big Waves |  |
| 494 | formation offensive | 0 | F-Neo | Néo Japon |  |
| 495 | formation offensive | 0 | F-Desert Lions | Lions du désert |  |
| 496 | formation offensive | 0 | F-Fire Dragon | Dragons de feu |  |
| 497 | formation offensive | 0 | F-Queen’s Knights | Knights of Queen |  |
| 498 | formation offensive | 0 | F-Empire | Empereurs |  |
| 499 | formation offensive | 0 | F-Unicorn | Licornes |  |
| 500 | formation offensive | 0 | F-Orpheus | Orphée |  |
| 501 | formation offensive | 0 | F-Matador | Toreros rouges |  |
| 502 | formation offensive | 0 | F-Kingdom | Kingdom |  |
| 503 | formation offensive | 0 | F-Bullet | Ogive |  |
| 504 | formation offensive | 0 | F-Tricolore | Roses griffons |  |
| 505 | formation offensive | 0 | F-Brigade | Brocken Bogue |  |
| 506 | formation offensive | 0 | F-Little Gigantes | Petits géants |  |
| 507 | formation offensive | 0 | F-Pantheon | Panthéon |  |
| 508 | formation offensive | 0 | F-Pandemonium | Pandémonium |  |
| 509 | formation offensive | 0 | F-Shadow | Ombre |  |
| 510 | formation offensive | 0 | F-Reaper | Faucheur |  |
| 511 | crampons | 0 | Test shoes | Chaussures prototypes |  |
| 512 | points | 0 | Friendship Points | Points d’amitié |  |
| 513 | points | 0 | Prestige Points | Points de motivation |  |
| 514 | formation offensive | 0 | F-Dark Angels | Anges noirs |  |
| 515 | formation offensive | 0 | F-Ogre | Ogres |  |
| 516 | formation offensive | 0 | F-Chaos | Chaos |  |
| 521 | maillot | 1000 | Gemini kit | Maillot Tempête |  |
| 522 | maillot | 1200 | Epsilon kit | Maillot Epsilon |  |
| 523 | maillot | 1500 | Genesis kit | Maillot Genesis |  |
| 525 | maillot | 0 | Secret Service kit | M. Services secrets |  |
| 526 | maillot | 0 | Alpine kit | Maillot Alpin |  |
| 527 | maillot | 0 | Cloister kit | Maillot Cloître |  |
| 528 | maillot | 0 | Redux kit | M. Nouv. Roy. Ac. |  |
| 529 | maillot | 0 | Fauxshore kit | Maillot Fauxshore |  |
| 530 | maillot | 0 | Mary Times kit | Maillot Mary Times |  |
| 531 | maillot | 0 | Dark Emperors kit | Maillot Emp. noirs |  |
| 532 | maillot | 0 | Triple C kit | Maillot Triple C |  |
| 533 | maillot | 0 | Robot Guards kit | Combinaison robot |  |
| 534 | maillot | 0 | Retro kit | Maillot rétro |  |
| 535 | maillot | 0 | Skull kit | Maillot squelette |  |
| 536 | maillot | 0 | Frog kit | Maillot grenouille |  |
| 537 | maillot | 0 | First star kit | Maillot étoile |  |
| 538 | maillot | 0 | Sailor kit | Maillot marin |  |
| 539 | maillot | 0 | Devotion kit | Maillot jeune fille |  |
| 541 | maillot | 0 | Terror kit | Maillot mal absolu |  |
| 542 | maillot | 0 | Martial kit | Maillot de pugilat |  |
| 543 | maillot | 0 | Bikers kit | Maillot de motard |  |
| 544 | maillot | 0 | Space kit | Maillot spatial |  |
| 545 | maillot | 0 | Moonlight kit | Maillot clair de lune |  |
| 546 | maillot | 0 | Stripe kit | Maillot rayé |  |
| 549 | maillot | 0 | Thunder kit | Maillot éclair |  |
| 550 | maillot | 0 | Mettle kit | Maillot de battant |  |
| 551 | maillot | 0 | Soldier kit | Maillot de guerrier |  |
| 552 | maillot | 0 | Future kit | Maillot futuriste |  |
| 553 | maillot | 0 | Prominence kit | Maillot Prominence |  |
| 554 | maillot | 0 | Diamond Dust kit | Maillot Diamond Dust |  |
| 555 | maillot | 0 | Legendary kit | Maillot légendaire |  |
| 556 | maillot | 0 | Slimline kit | Maillot minceur |  |
| 557 | maillot | 0 | Friendship kit | Maillot amitié |  |
| 558 | maillot | 0 | Intense kit | Maillot de fougue |  |
| 559 | maillot | 0 | Slipstream kit | Maillot sillage |  |
| 560 | maillot | 0 | Sturdy kit | Maillot robuste |  |
| 561 | maillot | 0 | Fearsome kit | Maillot imposant |  |
| 562 | maillot | 0 | Carbon-fibre kit | Maillot fibre de carbone |  |
| 563 | maillot | 0 | Smart kit | Maillot élégant |  |
| 564 | maillot | 0 | Spotty kit | Maillot à pois |  |
| 565 | maillot | 0 | Devil Army Z kit | Maillot Démons Z |  |
| 566 | maillot | 0 | Card kit | Maillot Cartes |  |
| 567 | maillot | 0 | Ogre kit | Maillot Ogres |  |
| 568 | maillot | 0 | Dark Angels kit | Maillot Anges noirs |  |
| 570 | crampons | 250 | Stardust boots | Chaussures stellaires |  |
| 571 | crampons | 0 | Stardust boots | Chaussures stellaires |  |
| 572 | crampons | 800 | Planet boots | Chauss. planétaires |  |
| 573 | crampons | 0 | Planet boots | Chauss. planétaires |  |
| 574 | crampons | 2000 | Space boots | Chaussures spatiales |  |
| 575 | crampons | 0 | Space boots | Chaussures spatiales |  |
| 576 | crampons | 180 | Security boots | Chauss. de sécurité |  |
| 577 | crampons | 0 | Security boots | Chauss. de sécurité |  |
| 578 | crampons | 250 | Snow boots | Crampons de neige |  |
| 579 | crampons | 0 | Snow boots | Crampons de neige |  |
| 580 | crampons | 400 | Discipline boots | Cram. de méditation |  |
| 581 | crampons | 0 | Discipline boots | Cram. de méditation |  |
| 582 | crampons | 600 | Jet black boots | Crampons de jais |  |
| 583 | crampons | 0 | Jet black boots | Crampons de jais |  |
| 584 | crampons | 1200 | Twilight boots | Chaussures du soir |  |
| 585 | crampons | 0 | Twilight boots | Chaussures du soir |  |
| 586 | crampons | 1600 | Marine boots | Crampons marins |  |
| 587 | crampons | 0 | Marine boots | Crampons marins |  |
| 588 | crampons | 10000 | Shadow boots | Crampons obscurs |  |
| 589 | crampons | 0 | Shadow boots | Crampons obscurs |  |
| 590 | crampons | 800 | Naniwa boots | Crampons de fille |  |
| 591 | crampons | 0 | Naniwa boots | Crampons de fille |  |
| 592 | crampons | 0 | Guard boots （PK） | Robot-grolles |  |
| 593 | crampons | 0 | Guard boots （GK） | Robot-grolles |  |
| 594 | crampons | 10000 | Maize boots | Crampons du dédale |  |
| 596 | crampons | 20000 | Legendary boots | Crampons légendaires |  |
| 597 | crampons | 0 | Luxury boots | Chaussures bling-bling |  |
| 598 | crampons | 1600 | Bikers boots | Chaussures de motard |  |
| 599 | crampons | 0 | Bikers boots | Chaussures de motard |  |
| 600 | crampons | 400 | Martial boots | Chaussures de pugilat |  |
| 601 | crampons | 0 | Martial boots | Chaussures de pugilat |  |
| 602 | crampons | 250 | White boots | Crampons immaculés |  |
| 603 | crampons | 2000 | Vacuum boots | Crampons de vide |  |
| 604 | crampons | 1600 | Wrath boots | Crampons déchaînés |  |
| 605 | crampons | 120 | Chequered boots | Chaussures à damier |  |
| 606 | crampons | 100 | Fresh boots | Cram. de fraîcheur |  |
| 607 | crampons | 180 | Thermo boots | Cram. thermoformés |  |
| 608 | crampons | 2000 | Scorched boots | Crampons incendiaires |  |
| 609 | crampons | 0 | Scorched boots | Crampons incendiaires |  |
| 610 | crampons | 2000 | Frozen boots | Crampons glaciaux |  |
| 611 | crampons | 0 | Frozen boots | Crampons glaciaux |  |
| 612 | crampons | 1600 | New generation boots | Chaussures next gen. |  |
| 613 | crampons | 3800 | Chaos boots | Crampons d’amalgame |  |
| 614 | crampons | 0 | Chaos boots | Crampons d’amalgame |  |
| 615 | crampons | 0 | New generation boots | Chaussures next gen. |  |
| 616 | crampons | 5000 | Apostles boots | Crampons Messagers |  |
| 617 | crampons | 5000 | Devil Army Z boots | Crampons Démons Z |  |
| 618 | crampons | 6400 | Dark Angels boots | Crampons Anges noirs |  |
| 619 | crampons | 7200 | Ogre boots | Crampons Ogres |  |
| 620 | crampons | 0 | Devil Army Z boots | Crampons Démons Z |  |
| 621 | crampons | 0 | Dark Angels boots | Crampons Anges noirs |  |
| 625 | gants | 4400 | Apostles gloves | Gants Messagers |  |
| 626 | gants | 4400 | Devil Army Z gloves | Gants Démons Z |  |
| 627 | gants | 5600 | Dark Angels gloves | Gants Anges noirs |  |
| 628 | gants | 6400 | Ogre gloves | Gants Ogre |  |
| 629 | gants | 4400 | Card gloves | Gants Cartes |  |
| 630 | gants | 250 | Micro gloves | Gants micro-force |  |
| 631 | gants | 800 | Macro gloves | Gants macro-force |  |
| 632 | gants | 2000 | Big Bang gloves | Gants du Big Bang |  |
| 633 | gants | 0 | Macro gloves plus | Gants macro-force + |  |
| 634 | gants | 180 | Iron wall gloves | Gants de protection |  |
| 635 | gants | 250 | Northern gloves | Gants du Grand Nord |  |
| 636 | gants | 400 | Kung fu gloves | Gants de kung-fu |  |
| 637 | gants | 600 | Strong man gloves | Gants de puissance |  |
| 638 | gants | 1200 | Sunset gloves | Gants du crépuscule |  |
| 639 | gants | 1600 | Resort gloves | Gants de plage |  |
| 640 | gants | 2800 | Betrayal gloves | Gants de traîtrise |  |
| 641 | gants | 800 | Maiden gloves | Gants de demoiselle |  |
| 642 | gants | 0 | Guard gloves | Gants de robot |  |
| 643 | gants | 3800 | Forest gloves | Gants forestiers |  |
| 644 | gants | 6400 | Legendary gloves | Gants légendaires |  |
| 645 | gants | 0 | Agent gloves | Gants des agents |  |
| 646 | gants | 800 | Corona gloves | Gants couronne solaire |  |
| 647 | gants | 800 | Aurora gloves | Gants de l’aube |  |
| 648 | gants | 400 | New generation gloves | Gants next gen. |  |
| 649 | gants | 100 | Practice gloves | Gants d’entraînement |  |
| 650 | gants | 120 | Air gloves | Gants aériens |  |
| 651 | gants | 800 | Nature gloves | Gants au naturel |  |
| 652 | gants | 400 | Steel gloves | Gants d’acier |  |
| 653 | gants | 250 | Passion gloves | Gants de fougue |  |
| 654 | gants | 400 | Pretty gloves 2 | Gants mignons 2 |  |
| 655 | gants | 600 | Surefire win gloves | Gants de triomphe |  |
| 656 | gants | 180 | Fresh gloves | Gants de fraîcheur |  |
| 657 | gants | 1200 | Destruction gloves | Gants de destruction |  |
| 658 | gants | 2000 | Space-time gloves | Gts spatio-temporels |  |
| 660 | bracelet | 350 | Titanium bracelet | Bracelet en titane |  |
| 661 | bracelet | 350 | Friendship bracelet | Bracelet de l’amitié |  |
| 662 | bracelet | 500 | Passion bracelet | Bracelet de fougue |  |
| 663 | bracelet | 1600 | Land bracelet | Bracelet des plaines |  |
| 664 | bracelet | 850 | Peach bracelet | Bracelet rose |  |
| 665 | bracelet | 500 | Stylish bracelet | Bracelet stylé |  |
| 666 | bracelet | 30000 | Strongest bracelet | Bracelet ultime |  |
| 667 | bracelet | 2200 | Exotic bracelet | Bracelet exotique |  |
| 668 | bracelet | 8000 | Cosmos bracelet | Bracelet cosmique |  |
| 676 | pendentif | 0 | Faithful pendant | Pendentif de la foi |  |
| 677 | pendentif | 0 | Pure pendant | Pendentif de pureté |  |
| 678 | pendentif | 0 | Noble pendant | Pendentif noble |  |
| 679 | pendentif | 0 | Bright pendant | Pendentif lumineux |  |
| 680 | pendentif | 300 | Bronze power pendant | Pendentif End. bronze |  |
| 681 | pendentif | 1000 | Silver power pendant | Pendentif End. argent |  |
| 682 | pendentif | 1800 | Gold power pendant | Pendentif End. or |  |
| 683 | pendentif | 300 | Bronze shield pendant | Pendentif Puiss. bronze |  |
| 684 | pendentif | 1000 | Silver shield pendant | Pendentif Puiss. argent |  |
| 685 | pendentif | 1800 | Gold shield pendant | Pendentif Puiss. or |  |
| 700 | manuel | 3200 | Eternal Blizzard | Blizzard éternel | Eternal Blizzard |
| 701 | manuel | 3600 | Fireball Storm | Tempête de feu | Fireball Storm |
| 702 | manuel | 1800 | Tsunami Boost | Tir tsunami | Tsunami Boost |
| 703 | manuel | 14000 | Death Zone 2 | Triangle de la mort 2 | Death Zone 2 |
| 704 | manuel | 16000 | The Earth | La terre | The Earth |
| 705 | manuel | 1400 | Rainbow Arc | Tir arc-en-ciel | Rainbow Arc |
| 706 | manuel | 2200 | Astro Break | Tir astral | Astro Break |
| 707 | manuel | 1800 | Acrobat Bomber | Artilleur acrobatique | Acrobat Bomber |
| 708 | manuel | 2200 | Kung Fu Fighting | Attaque kung-fu | Kung Fu Fighting |
| 709 | manuel | 1400 | Double Grenade | Double grenade | Double Grenade |
| 710 | manuel | 800 | Gyro Head | Tête giratoire | Gyro Head |
| 711 | manuel | 4200 | Revolution V | Révolution V | Revolution V |
| 712 | manuel | 600 | Heel Kick | Pied en marteau | Heel Kick |
| 713 | manuel | 3600 | Dragon Cannon | Canon du dragon | Dragon Cannon |
| 714 | manuel | 3600 | Dual Strike | Attaque en duo | Dual Strike |
| 715 | manuel | 10000 | Legendary Wolf | Loup légendaire | Legendary Wolf |
| 716 | manuel | 12000 | Emperor Penguin No. 1 | Manchot empereur n° 1 | Emperor Penguin No. 1 |
| 717 | manuel | 1400 | Bed Of Roses | Tir de la rose | Bed Of Roses |
| 718 | manuel | 3600 | Utter Gutsiness Club | Club tout-puissant | Utter Gutsiness Club |
| 719 | manuel | 3200 | Double Wrath Shot | Double tir fatal | Double Wrath Shot |
| 720 | manuel | 3600 | Land Dragon | Éveil du dragon | Land Dragon |
| 721 | manuel | 10000 | Tri-Pegasus | Tri-Pégase | Tri-Pegasus |
| 722 | manuel | 14000 | Inazuma-1 Drop | Sup. tr. tonnerre | Inazuma-1 Drop |
| 723 | manuel | 2600 | Ganymede Ray | Rayon Ganymède | Ganymede Ray |
| 724 | manuel | 1800 | Leaping Thunder | Éclair bondissant | Leaping Thunder |
| 725 | manuel | 10000 | Eagle Buster | Attaque de l’aigle | Eagle Buster |
| 726 | manuel | 4200 | Butterfly Trance | Danse des papillons | Butterfly Trance |
| 727 | manuel | 10000 | Cosmic Blast | Frappe cosmique | Cosmic Blast |
| 728 | manuel | 14000 | Gaia Break | Frappe de Gaïa | Gaia Break |
| 729 | manuel | 2200 | Spectacle Crash | Brise-lunettes | Spectacle Crash |
| 730 | manuel | 10000 | Twin Boost F | Tornade puissance 2 | Twin Boost F |
| 731 | manuel | 10000 | Double Tornado | Tornade double | Double Tornado |
| 732 | manuel | 2200 | Security Shot | Tir de sécurité | Security Shot |
| 733 | manuel | 14000 | Supernova | Supernova | Supernova |
| 734 | manuel | 14000 | Space Penguin | Manchot spatial | Space Penguin |
| 735 | manuel | 4200 | Wyvern Crash | Choc de la vouivre | Wyvern Crash |
| 736 | manuel | 10000 | Wyvern Blizzard | Blizzard de la vouivre | Wyvern Blizzard |
| 737 | manuel | 18000 | Cross Fire | Feu glacé | Cross Fire |
| 738 | manuel | 14000 | Dark Phoenix | Phénix noir | Dark Phoenix |
| 739 | manuel | 10000 | Triple Boost | Triple tir | Triple Boost |
| 740 | manuel | 16000 | Neo Galaxy | Nouvelle galaxie | Neo Galaxy |
| 741 | manuel | 2200 | Assault Shot | Frappe d’assaut | Assault Shot |
| 742 | manuel | 16000 | God Break | Tir solaire | God Break |
| 743 | manuel | 1000 | Megaton Head | Tête explosive | Megaton Head |
| 744 | manuel | 2200 | Steeple Shot | Tour de la comète | Steeple Shot |
| 745 | manuel | 4200 | Meteor Blade | Météore géant | Meteor Blade |
| 746 | manuel | 10000 | Gungnir | Gungnir | Gungnir |
| 747 | manuel | 10000 | Atomic Flare | Éruption solaire | Atomic Flare |
| 748 | manuel | 10000 | Northern Impact | Impact nordique | Northern Impact |
| 749 | manuel | 16000 | Fire Blizzard | Blizzard enflammé | Fire Blizzard |
| 750 | manuel | 18000 | Cross Fire | Feu glacé | Cross Fire |
| 751 | manuel | 16000 | Fire Blizzard | Blizzard enflammé | Fire Blizzard |
| 752 | manuel | 3600 | Doom Spear | Lance des ténèbres | Doom Spear |
| 753 | manuel | 18000 | Doom Break | Choc des ténèbres | Doom Break |
| 754 | manuel | 18000 | Shadow Ray | Rayon noir | Shadow Ray |
| 755 | manuel | 10000 | Celestial Smash | Frappe stellaire | Celestial Smash |
| 760 | manuel | 1800 | Deceptor Dribble | Dribble spectral | Deceptor Dribble |
| 761 | manuel | 2200 | Invisible Fake | Camouflage | Invisible Fake |
| 762 | manuel | 2200 | Gale Dash | Course tempête | Gale Dash |
| 763 | manuel | 3600 | Three-Legged Rush | Trépied turbo | Three-Legged Rush |
| 764 | manuel | 1800 | Aurora Dribble | Dribble boréal | Aurora Dribble |
| 765 | manuel | 200 | Double Touch | Une-deux solitaire | Double Touch |
| 766 | manuel | 4200 | Dual Pass | Passe en duo | Dual Pass |
| 767 | manuel | 600 | Bubble Gum | Chewing-gum | Bubble Gum |
| 768 | manuel | 1800 | Prima Donna | Prima donna | Prima Donna |
| 769 | manuel | 3200 | Armadillo Circus | Tatou de cirque | Armadillo Circus |
| 770 | manuel | 4400 | Breakthrough 2 | Passage en force 2 | Breakthrough 2 |
| 771 | manuel | 10000 | Triple Dash | Course triple | Triple Dash |
| 772 | manuel | 3200 | Lightning Sprint | Sprint éclair | Lightning Sprint |
| 773 | manuel | 3200 | Aikido | Danse charmante | Aikido |
| 774 | manuel | 2200 | Mole Shuffle | Taupe factice | Mole Shuffle |
| 775 | manuel | 1600 | Dark Whirlwind | Tourbillon de poison | Dark Whirlwind |
| 776 | manuel | 1400 | Warp Drive | Tunnel alternatif | Warp Drive |
| 777 | manuel | 1800 | Meteor Shower | Pluie de météores | Meteor Shower |
| 778 | manuel | 3800 | Southern Cross | Croix du Sud | Southern Cross |
| 779 | manuel | 1000 | Ribbon Shower | Danse du ruban | Ribbon Shower |
| 780 | manuel | 2200 | Big Fan | Coup d’éventail | Big Fan |
| 781 | manuel | 4200 | Flame Veil | Voile de feu | Flame Veil |
| 782 | manuel | 4200 | Water Veil | Voile d’eau | Water Veil |
| 793 | manuel | 3200 | Shooting Star | Étoile filante | Shooting Star |
| 794 | manuel | 600 | Land Of Ice | Patinoire | Land Of Ice |
| 795 | manuel | 2200 | Clone Defence | Tacle puissance 3 | Clone Defence |
| 796 | manuel | 3200 | Circus Block | Tacle périlleux | Circus Block |
| 797 | manuel | 2200 | Heavy Mettle | Ballon de plomb | Heavy Mettle |
| 798 | manuel | 2200 | The Tower | La tour | The Tower |
| 799 | manuel | 600 | Photon Crash | Flash photonique | Photon Crash |
| 800 | manuel | 1800 | Gravitation | Gravité | Gravitation |
| 801 | manuel | 3200 | Dual Storm | Flammes en duo | Dual Storm |
| 802 | manuel | 400 | Supreme Spin | Toupie géante | Supreme Spin |
| 803 | manuel | 1000 | Fake Bomber | Feinte de la bombe | Fake Bomber |
| 804 | manuel | 2200 | Volcano Cut | Volcan circulaire | Volcano Cut |
| 805 | manuel | 600 | Super Sumo Stomp | Sumo-écrasement | Super Sumo Stomp |
| 806 | manuel | 3600 | Planet Shield | Lancer de planète | Planet Shield |
| 807 | manuel | 10000 | Sigma Zone | Zone sigma | Sigma Zone |
| 808 | manuel | 3200 | Double Cyclone | Double cyclone | Double Cyclone |
| 809 | manuel | 4400 | No Escape | Sans issue | No Escape |
| 810 | manuel | 1800 | Flame Dance | Danse ardente | Flame Dance |
| 811 | manuel | 3200 | Asteroid Belt | Astéroïdes | Asteroid Belt |
| 812 | manuel | 10000 | Body Shield | File indienne | Body Shield |
| 813 | manuel | 2200 | Perimeter Zone | Zone analytique | Perimeter Zone |
| 814 | manuel | 3600 | Mega Wall | Méga mur | Mega Wall |
| 815 | manuel | 3600 | Road Roller | Tacle compacteur | Road Roller |
| 816 | manuel | 1800 | Sleeping Dust | Parfum enivrant | Sleeping Dust |
| 817 | manuel | 4200 | Ignite Steal | Tacle incendiaire | Ignite Steal |
| 818 | manuel | 3600 | Whale Guard | Baleine furieuse | Whale Guard |
| 819 | manuel | 2600 | Whirlwind Force | Tourbillon vivant | Whirlwind Force |
| 820 | manuel | 10000 | Mad Express | Train fou | Mad Express |
| 821 | manuel | 4200 | Frozen Steal | Tacle glacial | Frozen Steal |
| 822 | manuel | 4200 | Stone Wall | Mur de roches | Stone Wall |
| 823 | manuel | 10000 | Perfect Tower | Tour parfaite | Perfect Tower |
| 832 | manuel | 4200 | Mugen The Hand | Mains de l’infini | Mugen The Hand |
| 833 | manuel | 1400 | Utter Gutsiness Catch | Arrêt tout-puissant | Utter Gutsiness Catch |
| 834 | manuel | 1000 | Fireball Head | Tête ardente | Fireball Head |
| 835 | manuel | 1400 | Aurora Curtain | Rideau boréal | Aurora Curtain |
| 836 | manuel | 2200 | Table-Turner | Excavation | Table-Turner |
| 837 | manuel | 1800 | Flame Breath | Cracheur de feu | Flame Breath |
| 838 | manuel | 10000 | Beast Fang | Morsure sauvage | Beast Fang |
| 839 | manuel | 4200 | Drill Smasher | Perceuse | Drill Smasher |
| 840 | manuel | 3200 | Clone Block | Arrêt puissance 3 | Clone Block |
| 842 | manuel | 1200 | Claw Slash | Ongles acérés | Claw Slash |
| 843 | manuel | 3600 | Dual Smash | Double pression | Dual Smash |
| 844 | manuel | 3600 | Double Rocket | Double fusée | Double Rocket |
| 845 | manuel | 1000 | Flower Power | Trombe de pétales | Flower Power |
| 846 | manuel | 200 | Swan Dive | Saut de l’ange | Swan Dive |
| 847 | manuel | 12000 | Triple God Hand | Triple main céleste | Triple God Hand |
| 848 | manuel | 1400 | Black Hole | Trou noir | Black Hole |
| 849 | manuel | 2200 | Safety First | Arrêt de sécurité | Safety First |
| 850 | manuel | 2200 | Wormhole | Trou de ver | Wormhole |
| 851 | manuel | 14000 | Temporal Wall | Mur temporel | Temporal Wall |
| 852 | manuel | 10000 | Procyon Net | Filet stellaire | Procyon Net |
| 853 | manuel | 1800 | Fist of Justice | Poing de la justice | Fist of Justice |
| 854 | manuel | 4200 | Burnout | Carbonisation | Burnout |
| 855 | manuel | 4200 | Ice Block | Bloc de glace | Ice Block |
| 856 | manuel | 3200 | Needle Hammer | Barrage électrique | Needle Hammer |
| 879 | manuel (?) | 0 | Banana Shot | Tir banane |  |
| 880 | manuel (?) | 0 | The Tube | Le rouleau |  |
| 881 | manuel (?) | 0 | Sky’s the Limit | Route du ciel |  |
| 882 | manuel (?) | 0 | Box Lock | Bloc défensif |  |
| 883 | manuel (?) | 0 | Dual Typhoon | Les typhons jumeaux |  |
| 884 | manuel (?) | 0 | Absolute Knights | Chevaliers absolus |  |
| 885 | manuel (?) | 0 | Perfect Zone Press | Zone de pressing parfait |  |
| 886 | manuel (?) | 0 | Invincible Lance | Lance invincible |  |
| 887 | manuel (?) | 0 | Andes Antlion | Piège de sable des Andes |  |
| 888 | manuel (?) | 0 | Ghost Lock | Blocage spectral |  |
| 889 | manuel (?) | 0 | Crescent Moon | Lune montante |  |
| 890 | manuel (?) | 0 | Rolling Thunder | Roulement de tonnerre |  |
| 891 | manuel (?) | 0 | Royal Road | Route sacrée |  |
| 892 | manuel (?) | 0 | Catenaccio Counter | Contre-attaque catenaccio |  |
| 893 | manuel (?) | 0 | Amazon Wave | Vague amazonienne |  |
| 894 | manuel (?) | 0 | Circular Drive | Impulsion circulaire |  |
| 895 | manuel (?) | 0 | Godspeed | Sainte lumière |  |
| 896 | manuel (?) | 0 | Dark Thunder | Tonnerre obscur |  |
| 897 | manuel (?) | 0 | Slow-Mo | Ralentissement |  |
| 898 | manuel (?) | 0 | Fast Forward | Accélération |  |
| 899 | manuel (?) | 0 | Trapdance | Danse éclair |  |
| 900 | manuel (?) | 0 | Big Ghost Lock （TEMP） | ゴーストロック大(仮) |  |
| 901 | manuel | 0 | Keeper Plus | Gardien + | Keeper Plus |
| 902 | manuel | 0 | Speed Plus | Vitesse + | Speed Plus |
| 903 | manuel | 0 | Shoot Plus | Tir + | Shoot Plus |
| 904 | manuel | 0 | Defence Plus | Défense + | Defence Plus |
| 905 | manuel | 0 | Offence Plus | Attaque + | Offence Plus |
| 906 | manuel | 0 | Recovery | Rétablissement | Recovery |
| 907 | manuel | 0 | Trickery! | Simulation | Trickery! |
| 908 | manuel | 0 | Charm Up! | Séductrice | Charm Up! |
| 909 | manuel | 0 | Cool Up! | Séducteur | Cool Up! |
| 910 | manuel | 0 | Economy! | Économies | Economy! |
| 911 | manuel | 0 | Big Moves! | Super techniques | Big Moves! |
| 912 | manuel | 0 | Power Element | Super éléments | Power Element |
| 913 | manuel | 30000 | Study | Travailleur | Study |
| 914 | manuel | 30000 | Slack Off | Fainéant | Slack Off |
| 915 | manuel | 0 | Critical! | Critique | Critical! |
| 916 | manuel | 0 | No Element | Sans élément | No Element |
| 917 | manuel | 0 | Lucky! | Super chance | Lucky! |
| 918 | manuel | 0 | Jinx | Super poisse | Jinx |
| 919 | manuel | 0 | Speed Force | Vitesse pour tous | Speed Force |
| 920 | manuel | 0 | Shot Force | Tir pour tous | Shot Force |
| 921 | manuel | 0 | Defence Force | Défense pour tous | Defence Force |
| 922 | manuel | 0 | Offence Force | Attaque pour tous | Offence Force |
| 923 | manuel | 0 | Never Give Up | Rage de vaincre | Never Give Up |
| 924 | manuel | 0 | Move It! | En avant ! | Move It! |
| 925 | manuel | 0 | Everyone Move It! | Tous en avant ! | Everyone Move It! |
| 926 | manuel | 0 | Comeback Kid | Second souffle | Comeback Kid! |
| 927 | manuel | 0 | Put Your Back Into It! | Donne-toi à fond ! | Put Your Back Into It! |
| 951 | maillot | 0 | Inazuma National kit | Maillot Inazuma Japon |  |
| 952 | maillot | 0 | Big Waves kit | Maillot Big Waves |  |
| 953 | maillot | 0 | Desert Lions kit | Maillot Lions du désert |  |
| 954 | maillot | 0 | Fire Dragon kit | Maillot Dragons de feu |  |
| 955 | maillot | 0 | Queen’s Knights kit | Maillot K. of Queen |  |
| 956 | maillot | 0 | Empire kit | Maillot Empereurs |  |
| 957 | maillot | 0 | Unicorn kit | Maillot Licornes |  |
| 958 | maillot | 0 | Orpheus kit | Maillot Orphée |  |
| 959 | maillot | 0 | Kingdom kit | Maillot Kingdom |  |
| 960 | maillot | 0 | Little Gigantes kit | Maillot Petits géants |  |
| 961 | maillot | 0 | Neo National kit | Maillot Néo Japon |  |
| 962 | maillot | 0 | Team D kit | Maillot Équipe D |  |
| 963 | maillot | 0 | Zoolan kit | Maillot Zoolan |  |
| 964 | maillot | 0 | Rose Griffons kit | Maillot Roses griffons |  |
| 965 | maillot | 0 | Matador kit | Maillot Toreros rouges |  |
| 966 | maillot | 0 | Brocken kit | Maillot Brocken Bogue |  |
| 967 | maillot | 0 | Crusaders kit | Maillot Antilopes |  |
| 971 | crampons | 100 | Inazuma National boots | Cram. Inazuma Japon |  |
| 972 | crampons | 800 | Big Waves boots | Crampons Big Waves |  |
| 973 | crampons | 600 | Desert Lions boots | Cram. Lions du désert |  |
| 974 | crampons | 2000 | Fire Dragon boots | Cram. Dragons de feu |  |
| 975 | crampons | 2000 | Knights boots | Crampons K. of Queen |  |
| 976 | crampons | 2800 | Empire boots | Crampons Empereurs |  |
| 977 | crampons | 3200 | Unicorn boots | Crampons Licornes |  |
| 978 | crampons | 5000 | Orpheus boots | Crampons Orphée |  |
| 979 | crampons | 3200 | Kingdom boots | Crampons Kingdom |  |
| 980 | crampons | 4400 | Victoirean boots | Crampons de Costail |  |
| 981 | crampons | 1200 | Neo National boots | Crampons Néo Japon |  |
| 982 | crampons | 2400 | Vengeance boots | Crampons vengeurs |  |
| 983 | crampons | 3800 | Ambition boots | Crampons d’ambition |  |
| 984 | crampons | 3200 | Champagne shoes | Crampons Champagne |  |
| 985 | crampons | 2400 | Flamenco boots | Crampons Flamenco |  |
| 986 | crampons | 2000 | Mighty boots | Crampons dominants |  |
| 987 | crampons | 2800 | Bafana boots | Crampons Bafana |  |
| 991 | gants | 100 | Inazuma National gloves | Gants Inazuma Japon |  |
| 992 | gants | 1200 | Big Waves gloves | Gants Big Waves |  |
| 993 | gants | 2000 | Desert Lions gloves | Gants Lions du désert |  |
| 994 | gants | 2800 | Fire Dragon gloves | Gants Dragons de feu |  |
| 995 | gants | 3800 | Knights gloves | Gants K. of Queen |  |
| 996 | gants | 4400 | Empire gloves | Gants Empereurs |  |
| 997 | gants | 5000 | Unicorn gloves | Gants Licornes |  |
| 998 | gants | 5000 | Orpheus gloves | Gants Orphée |  |
| 999 | gants | 5600 | Kingdom gloves | Gants Kingdom |  |
| 1000 | gants | 5600 | Victoirean gloves | Gants de Costail |  |
| 1001 | gants | 2400 | Neo National gloves | Gants Néo Japon |  |
| 1002 | gants | 4400 | Vengeance gloves | Gants vengeurs |  |
| 1003 | gants | 5600 | Ambition gloves | Gants d’ambition |  |
| 1004 | gants | 2800 | Champagne gloves | Gants Champagne |  |
| 1005 | gants | 3200 | Flamenco gloves | Gants Flamenco |  |
| 1006 | gants | 3200 | Mighty gloves | Gants dominants |  |
| 1007 | gants | 3800 | Bafana gloves | Gants Bafana |  |
| 1011 | points | 0 | Experience | Expérience |  |
| 1012 | points | 0 | Prestige Points | Points de motivation |  |
| 1013 | points | 0 | Friendship Points | Points d’amitié |  |

## Coffres

Source : `treasurebox.dat` (contenu), `mrobj` (fiches de type 3) reliées à un `0x4021 (4, n°…)` du script de carte `.mbld` (C17). **356 coffres posés**, chacun sur une seule carte ; cases avec un objet jamais posées : 806, 807. Objet = paire n° 0 (`IZ_TYPE`).

**Chapitre = hypothèse** (C19, C23) : chapitre où la carte devient accessible. Source : « graphe : région r » (atteinte depuis la carte générale), « cité » (1re scène de l'histoire qui cite la carte, pas avant son groupe mrXX), « région » (chapitre où son groupe est le plus cité), « voisin » (le plus tard des cartes qui y mènent), « après la fin » (`SCRIPTINFOMAP.TXT`), « vu en jeu », « inconnu » (« ? » : aucune source, souvent les anciennes régions d'IE2, #7). À vérifier en jeu.

Par chapitre : 1 : 38, 2 : 14, 3 : 5, 4 : 18, 5 : 49, 6 : 18, 7 : 23, 8 : 27, 9 : 31, 10 : 5, après la fin : 50, ? : 78.

| Coffre | Carte | Lieu | Chapitre | Source | Exige | Objet | Autres paires |
|---|---|---|---|---|---|---|---|
| 1 | mr07b03 | Raimon Gate | 1 | graphe : point 22 |  | Red token |  |
| 2 | mr07b03 | Raimon Gate | 1 | graphe : point 22 |  | Fake Bomber |  |
| 3 | mr07b03 | Raimon Gate | 1 | graphe : point 22 |  | Chequered boots |  |
| 4 | mr07b03 | Raimon Gate | 1 | graphe : point 22 |  | Yellow token |  |
| 6 | mr19b01 | Raimon Club Room | 1 | graphe : point 22 |  | Practice gloves |  |
| 7 | mr19b01 | Raimon Club Room | 1 | graphe : point 22 |  | Prestige Points × 90 |  |
| 8 | mr19b01 | Raimon Club Room | 1 | graphe : point 22 |  | Three-Legged Rush |  |
| 11 | mr19i01 | Main Building GF | après la fin | graphe : point 22, passage fermé avant |  | Prestige Points × 2800 |  |
| 12 | mr19i01 | Main Building GF | après la fin | graphe : point 22, passage fermé avant |  | Special bar |  |
| 16 | mr19i02 | Main Building 1F | après la fin | graphe : point 22, passage fermé avant |  | Inazuma Ticket |  |
| 17 | mr19i02 | Main Building 1F | après la fin | graphe : point 22, passage fermé avant |  | Inazuma boots |  |
| 21 | mr19i04 | Main Building 2F | après la fin | graphe : point 22, passage fermé avant |  | Ghost Lock |  |
| 22 | mr19i04 | Main Building 2F | après la fin | graphe : point 22, passage fermé avant |  | Final Notebook Vol. 9 |  |
| 36 | mr02b03 | River Bank Pitch | 1 | graphe : point 24 |  | Cookie bar |  |
| 37 | mr02b03 | River Bank Pitch | 1 | graphe : point 24 |  | Warp Drive |  |
| 38 | mr02b03 | River Bank Pitch | 1 | graphe : point 24 |  | Sports drink |  |
| 41 | mr02b04 | River Bank | 1 | graphe : point 24 |  | Youth boots |  |
| 42 | mr02b04 | River Bank | 1 | graphe : point 24 |  | Mineral water |  |
| 43 | mr02b04 | River Bank | 1 | graphe : point 24 |  | Blue token |  |
| 46 | mr02b05 | Mark’s Street | 1 | graphe : point 26 |  | Rice ball |  |
| 47 | mr02b05 | Mark’s Street | 1 | graphe : point 26 |  | Milk |  |
| 56 | mr07i02 | Mark’s Room | 1 | graphe : point 26 |  | Prestige Points × 150 |  |
| 61 | mr02b07 | Inazuma Station | 1 | graphe : point 25 |  | F-Crane Wings |  |
| 62 | mr02b07 | Inazuma Station | 1 | graphe : point 25 |  | Red token |  |
| 63 | mr02b07 | Inazuma Station | 1 | graphe : point 25 |  | Security Shot |  |
| 66 | mr02b08 | Shopping Area | 1 | graphe : point 25 |  | God Hand |  |
| 67 | mr02b08 | Shopping Area | 1 | graphe : point 25 |  | Prestige Points × 80 |  |
| 68 | mr02b08 | Shopping Area | 1 | graphe : point 25 |  | Mineral water |  |
| 76 | mr02b10 | Warehouse Area | 1 | graphe : point 25 |  | Red token × 3 |  |
| 81 | mr02b11 | Entertainment Alley | 1 | graphe : point 25 |  | Dirty bracelet |  |
| 82 | mr02b11 | Entertainment Alley | 1 | graphe : point 25 |  | Rice ball |  |
| 86 | mr02b12 | Shopping Area Pitch | 1 | graphe : point 25 |  | Yellow token × 3 |  |
| 87 | mr02b12 | Shopping Area Pitch | 1 | graphe : point 25 |  | F-Infinite Wall |  |
| 88 | mr02b12 | Shopping Area Pitch | 1 | graphe : point 25 |  | Cookie bar |  |
| 91 | mr02b15 | Hidden Hill | 2 | graphe : point 31 |  | F-Midfield Block |  |
| 92 | mr02b15 | Hidden Hill | 2 | graphe : point 31 |  | Cookie bar |  |
| 93 | mr02b15 | Hidden Hill | 2 | graphe : point 31 |  | Noodles |  |
| 101 | mr02i05 | Rai Rai Noodles | 1 | graphe : point 25 |  | Noodles |  |
| 111 | mr02i08 | Maid Café | 1 | graphe : point 25 |  | Health bracelet |  |
| 121 | mr03b01 | Royal Academy | ? | inconnu | eve36135626 | Royal boots |  |
| 131 | mr08b01 | Umbrella Junior High | ? | inconnu | eve36112626 | Cookie bar |  |
| 132 | mr08b01 | Umbrella Junior High | ? | inconnu | eve36112626 | Gemini Ticket |  |
| 133 | mr08b01 | Umbrella Junior High | ? | inconnu | eve36112626 | Shoot Plus |  |
| 136 | mr20b01 | Tokyo International Airport | 1 | graphe : point 192 |  | Chequered boots |  |
| 137 | mr20b01 | Tokyo International Airport | 1 | graphe : point 192 |  | Mole Fake |  |
| 141 | mr20i01 | Tokyo International Airport | 1 | graphe : point 192 |  | Yellow token × 3 |  |
| 146 | mr20b04 | FF Stadium Entrance | 2 | graphe : point 191 |  | Blue token × 5 |  |
| 147 | mr20b04 | FF Stadium Entrance | 2 | graphe : point 191 |  | Graft boots |  |
| 148 | mr20b04 | FF Stadium Entrance | 2 | graphe : point 191 |  | Astro Break |  |
| 151 | mr20b05 | Football Federation Building | 2 | graphe : point 193 |  | Yellow token × 5 |  |
| 152 | mr20b05 | Football Federation Building | 2 | graphe : point 193 |  | F-442 Grid |  |
| 156 | mr20i03 | FF Stadium Hall | 2 | graphe : point 191 |  | Sports drink |  |
| 157 | mr20i03 | FF Stadium Hall | 2 | graphe : point 191 |  | Keeper Plus |  |
| 161 | mr20i05 | Football Federation Lobby | 2 | graphe : point 193 |  | Shoot Plus |  |
| 162 | mr20i05 | Football Federation Lobby | 2 | graphe : point 193 |  | Stamina bar |  |
| 171 | mr20b03 | Hobbes’s Hut | 3 | graphe : point 190 |  | Box Lock |  |
| 172 | mr20b03 | Hobbes’s Hut | 3 | graphe : point 190 |  | Friendship Points × 65 |  |
| 176 | mr20b06 | Near Hobbes’s Hut | 3 | graphe : point 190 |  | Red token × 5 |  |
| 177 | mr20b06 | Near Hobbes’s Hut | 3 | graphe : point 190 |  | Map of Osaka |  |
| 178 | mr20b06 | Near Hobbes’s Hut | 3 | graphe : point 190 |  | F-Phalanx |  |
| 181 | mr02b02 | Tower | 4 | graphe : point 23 |  | Map of Nara |  |
| 182 | mr02b02 | Tower | 4 | graphe : point 23 |  | Martial boots |  |
| 183 | mr02b02 | Tower | 4 | graphe : point 23 |  | Trickery! |  |
| 186 | mr02i11 | Tower Hut | 4 | graphe : point 23 |  | F-Bow & Arrow |  |
| 187 | mr02i11 | Tower Hut | 4 | graphe : point 23 |  | Memento gloves |  |
| 191 | mr01b07 | Inazuma Hospital | 4 | graphe : point 30 |  | Offence Plus |  |
| 192 | mr01b07 | Inazuma Hospital | 4 | graphe : point 30 |  | Yellow token × 5 |  |
| 193 | mr01b07 | Inazuma Hospital | 4 | graphe : point 30 |  | Flame bracelet |  |
| 196 | mr07i03 | Hospital 1F | 4 | graphe : point 30 |  | Friendship Points × 100 |  |
| 197 | mr07i03 | Hospital 1F | 4 | graphe : point 30 |  | Super water |  |
| 201 | mr01i27 | Hospital 2F | 4 | graphe : point 30 |  | Stylish bracelet |  |
| 206 | mr01i29 | Hospital Reception | 4 | graphe : point 30 |  | Blue token × 5 |  |
| 211 | mr19b02 | Raimon Gym | 4 | graphe : point 22, passage fermé avant |  | Yellow token × 5 |  |
| 212 | mr19b02 | Raimon Gym | 4 | graphe : point 22, passage fermé avant |  | Dragon Cannon |  |
| 216 | mr19i03 | Dormitory GF | 1 | graphe : point 22 |  | Prestige Points × 150 |  |
| 217 | mr19i03 | Dormitory GF | 1 | graphe : point 22 |  | Mineral water |  |
| 218 | mr19i03 | Dormitory GF | 1 | graphe : point 22 |  | Fresh boots |  |
| 221 | mr19i05 | Dormitory 1F | 1 | graphe : point 22 |  | Youth boots |  |
| 222 | mr19i05 | Dormitory 1F | 1 | graphe : point 22 |  | Blue token × 3 |  |
| 231 | mr21b01 | Liocott Airport | 5 | graphe : point 484 |  | Arrow boots |  |
| 232 | mr21b01 | Liocott Airport | 5 | graphe : point 484 |  | F-Butterfly |  |
| 236 | mr21b03 | Port Liocott | 5 | graphe : point 485 |  | Red token × 10 |  |
| 237 | mr21b03 | Port Liocott | 5 | graphe : point 485 |  | Super water |  |
| 241 | mr21b04 | Central Park | 5 | graphe : point 486 |  | Bullet boots |  |
| 242 | mr21b04 | Central Park | 5 | graphe : point 486 |  | Volcano Cut |  |
| 243 | mr21b04 | Central Park | 5 | graphe : point 486 |  | Hyper bar |  |
| 246 | mr22b01 | Shopping Area | 5 | graphe : point 233 |  | Muscle bracelet |  |
| 247 | mr22b01 | Shopping Area | 5 | graphe : point 233 |  | Friendship Points × 65 |  |
| 248 | mr22b01 | Shopping Area | 5 | graphe : point 233 |  | Dual Storm |  |
| 251 | mr22b02 | Dormitory | 5 | graphe : point 233 |  | Southern Cross |  |
| 252 | mr22b02 | Dormitory | 5 | graphe : point 233 |  | Divine Stamp |  |
| 253 | mr22b02 | Dormitory | 5 | graphe : point 233 |  | Bronze power pendant |  |
| 256 | mr22i03 | Dormitory GF | 5 | cité |  | Bronze shield pendant |  |
| 261 | mr22i04 | Dormitory 1F | 6 | cité |  | Circus Block |  |
| 262 | mr22i04 | Dormitory 1F | 6 | cité |  | Noodles |  |
| 266 | mr23b01 | Fountain Street | 5 | graphe : point 253 |  | Old pin badge |  |
| 267 | mr23b01 | Fountain Street | 5 | graphe : point 253 |  | Pretty gloves 2 |  |
| 268 | mr23b01 | Fountain Street | 5 | graphe : point 253 |  | Stylish bracelet |  |
| 271 | mr23b02 | Empty Plot | 5 | graphe : point 253 |  | Arrow boots |  |
| 272 | mr23b02 | Empty Plot | 5 | graphe : point 253 |  | Stamina bar |  |
| 273 | mr23b02 | Empty Plot | 5 | graphe : point 253 |  | Safety First |  |
| 274 | mr23b02 | Empty Plot | 5 | graphe : point 253 |  | Prestige Points × 770 |  |
| 276 | mr29b05 | Port Hydra | 5 | graphe : point 379 |  | Flame bracelet |  |
| 277 | mr29b05 | Port Hydra | 5 | graphe : point 379 |  | Friendship Points × 80 |  |
| 281 | mr29b11 | Route to Stadium | 5 | graphe : point 379 |  | Red token × 10 |  |
| 286 | mr29b12 | Route to Stadium | 5 | graphe : point 379 |  | Friendship bracelet |  |
| 287 | mr29b12 | Route to Stadium | 5 | graphe : point 379 |  | Smart boots |  |
| 291 | mr29b13 | Route to Stadium | 5 | graphe : point 379 |  | Jet black boots |  |
| 292 | mr29b13 | Route to Stadium | 5 | graphe : point 379 |  | Hyper bar |  |
| 296 | mr29b14 | Route to Stadium | 5 | graphe : point 379 |  | Bullet boots |  |
| 301 | mr29b15 | Route to Stadium | 5 | graphe : point 379 |  | Blue token × 10 |  |
| 302 | mr29b15 | Route to Stadium | 5 | graphe : point 379 |  | Super water |  |
| 306 | mr29b04 | Hydra Stadium Entrance | 5 | graphe : point 379 |  | Yellow token × 10 |  |
| 307 | mr29b04 | Hydra Stadium Entrance | 5 | graphe : point 379 |  | Bronze shield pendant |  |
| 311 | mr24b01 | Main Street | 8 | graphe : point 274 |  | Friendship Points × 100 |  |
| 312 | mr24b01 | Main Street | 8 | graphe : point 274 |  | Yellow token × 15 |  |
| 316 | mr24b02 | Park | 8 | graphe : point 274 |  | Blue token × 15 |  |
| 317 | mr24b02 | Park | 8 | graphe : point 274 |  | Lucky bracelet |  |
| 318 | mr24b02 | Park | 8 | graphe : point 274 |  | Critical! |  |
| 319 | mr24b02 | Park | 8 | graphe : point 274 |  | Twin Boost F |  |
| 321 | mr24b04 | Football Pitch | 8 | graphe : point 276 |  | Peach bracelet |  |
| 322 | mr24b04 | Football Pitch | 8 | graphe : point 276 |  | Lucky! |  |
| 323 | mr24b04 | Football Pitch | 8 | graphe : point 276 |  | Noodles |  |
| 324 | mr24b04 | Football Pitch | 8 | graphe : point 276 |  | No Escape |  |
| 325 | mr24b04 | Football Pitch | 8 | graphe : point 276 |  | Blue token × 10 |  |
| 331 | mr25b01 | Main Street | 6 | graphe : point 295 |  | Smart boots |  |
| 332 | mr25b01 | Main Street | 6 | graphe : point 295 |  | Armadillo Circus |  |
| 336 | mr25b02 | Statue Square | 6 | graphe : point 295 |  | Super water |  |
| 337 | mr25b02 | Statue Square | 6 | graphe : point 295 |  | Friendship Points × 110 |  |
| 341 | mr25b03 | Y-Junction | 6 | graphe : point 295 |  | Hyper bar |  |
| 346 | mr30b06 | Port Wildcat | 6 | graphe : point 400 |  | Yellow token × 10 |  |
| 351 | mr30b11 | Route to Stadium | 6 | graphe : point 400 |  | Falcon shoes |  |
| 356 | mr30b12 | Route to Stadium | 6 | graphe : point 400 |  | Cosmic Blast |  |
| 361 | mr30b13 | Route to Stadium | 6 | graphe : point 400 |  | F-Dot Prison |  |
| 362 | mr30b13 | Route to Stadium | 6 | graphe : point 400 |  | Prestige gloves |  |
| 363 | mr30b13 | Route to Stadium | 6 | graphe : point 400 |  | Prestige boots |  |
| 366 | mr30b15 | Route to Stadium | 6 | graphe : point 400 |  | Asteroid Belt |  |
| 371 | mr30b16 | Route to Stadium | 6 | graphe : point 400 |  | Prestige Points × 1120 |  |
| 372 | mr30b16 | Route to Stadium | 6 | graphe : point 400 |  | Absolute Knights |  |
| 376 | mr30b05 | Wildcat Stadium Entrance | 6 | graphe : point 400 |  | Friendship Points × 90 |  |
| 377 | mr30b05 | Wildcat Stadium Entrance | 6 | graphe : point 400 |  | Bronze power pendant |  |
| 386 | mr26b01 | Entrance | 7 | graphe : point 316 |  | Winged boots |  |
| 387 | mr26b01 | Entrance | 7 | graphe : point 316 |  | Breakthrough 2 |  |
| 391 | mr26b02 | Station | 7 | graphe : point 316 |  | Red token × 15 |  |
| 392 | mr26b02 | Station | 7 | graphe : point 316 |  | F-Phoenix |  |
| 396 | mr26b03 | Scrapyard | 7 | graphe : point 316 |  | Blue token × 15 |  |
| 401 | mr31b06 | Port Peacock | 7 | graphe : point 421 |  | Whale Guard |  |
| 402 | mr31b06 | Port Peacock | 7 | graphe : point 421 |  | Friendship Points × 120 |  |
| 406 | mr31b11 | Route to Stadium | 7 | graphe : point 421 |  | Red token × 15 |  |
| 411 | mr31b12 | Route to Stadium | 7 | graphe : point 421 |  | Double Tornado |  |
| 412 | mr31b12 | Route to Stadium | 7 | graphe : point 421 |  | Bikers boots |  |
| 413 | mr31b12 | Route to Stadium | 7 | graphe : point 421 |  | Old pin badge |  |
| 416 | mr31b13 | Route to Stadium | 7 | graphe : point 421 |  | No Element |  |
| 417 | mr31b13 | Route to Stadium | 7 | graphe : point 421 |  | Prestige Points × 777 |  |
| 421 | mr31b14 | Route to Stadium | 7 | graphe : point 421 |  | Victory boots |  |
| 422 | mr31b14 | Route to Stadium | 7 | graphe : point 421 |  | Jinx |  |
| 423 | mr31b14 | Route to Stadium | 7 | graphe : point 421 |  | The Tube |  |
| 426 | mr31b15 | Route to Stadium | 7 | graphe : point 421 |  | Land bracelet |  |
| 431 | mr31b16 | Route to Stadium | 7 | graphe : point 421 |  | Andes Antlion |  |
| 436 | mr31b05 | Peacock Stadium Entrance | 7 | graphe : point 423 |  | Bronze shield pendant |  |
| 441 | mr32b07 | Port Condor | 8 | graphe : point 442 |  | Yellow token × 15 |  |
| 442 | mr32b07 | Port Condor | 8 | graphe : point 442 |  | Special bar |  |
| 446 | mr32b06 | Condor Stadium Entrance | 8 | graphe : point 442 |  | Blue token × 15 |  |
| 451 | mr32b12 | Condor Tower 1F | 8 | graphe : point 442 |  | Red token × 15 |  |
| 452 | mr32b12 | Condor Tower 1F | 8 | graphe : point 442 |  | Special drink |  |
| 456 | mr32b13 | Condor Tower 2F | 8 | graphe : point 442 |  | Special bar |  |
| 457 | mr32b13 | Condor Tower 2F | 8 | graphe : point 442 |  | Yellow token × 15 |  |
| 461 | mr32b14 | Condor Tower 3F | 8 | graphe : point 442 |  | Growth boots |  |
| 462 | mr32b14 | Condor Tower 3F | 8 | graphe : point 442 |  | Motivator boots |  |
| 463 | mr32b14 | Condor Tower 3F | 8 | graphe : point 442 |  | Wrath boots |  |
| 466 | mr32b15 | Condor Tower 4F | 8 | graphe : point 442 |  | Old pin badge |  |
| 467 | mr32b15 | Condor Tower 4F | 8 | graphe : point 442 |  | Friendship Points × 150 |  |
| 471 | mr32b16 | Condor Tower 5F | 8 | graphe : point 442 |  | Rolling Thunder |  |
| 472 | mr32b16 | Condor Tower 5F | 8 | graphe : point 442 |  | Prestige Points × 975 |  |
| 476 | mr32b17 | Condor Tower 6F | 8 | graphe : point 442 |  | Pegasus Shot |  |
| 477 | mr32b17 | Condor Tower 6F | 8 | graphe : point 442 |  | Concert Ticket |  |
| 481 | mr27b01 | Main Street | 9 | graphe : point 337 |  | Yellow token × 15 |  |
| 482 | mr27b01 | Main Street | 9 | graphe : point 337 |  | Prestige Points × 1020 |  |
| 483 | mr27b01 | Main Street | 9 | graphe : point 337 |  | Stamina bar |  |
| 484 | mr27b01 | Main Street | 9 | graphe : point 337 |  | Bronze power pendant |  |
| 486 | mr27b02 | Back Alley | 9 | graphe : point 337 |  | Fine veggies |  |
| 487 | mr27b02 | Back Alley | 9 | graphe : point 337 |  | Fervour bracelet |  |
| 491 | mr27b03 | Side Street | 9 | graphe : point 337 |  | Exotic bracelet |  |
| 496 | mr33b08 | Port Turtle | 9 | graphe : point 463 |  | Fine veggies |  |
| 497 | mr33b08 | Port Turtle | 9 | graphe : point 463 |  | Silver shield pendant |  |
| 501 | mr33b11 | Route to Stadium | 9 | graphe : point 463 |  | Special bar |  |
| 506 | mr33b12 | Route to Stadium | 9 | graphe : point 463 |  | Fervour bracelet |  |
| 507 | mr33b12 | Route to Stadium | 9 | graphe : point 463 |  | Soul boots |  |
| 511 | mr33b14 | Route to Stadium | 9 | graphe : point 463 |  | Fine veggies |  |
| 512 | mr33b14 | Route to Stadium | 9 | graphe : point 463 |  | Brainy boots |  |
| 513 | mr33b14 | Route to Stadium | 9 | graphe : point 463 |  | Silver power pendant |  |
| 516 | mr33b15 | Route to Stadium | 9 | graphe : point 463 |  | Catenaccio Counter |  |
| 517 | mr33b15 | Route to Stadium | 9 | graphe : point 463 |  | Special drink |  |
| 518 | mr33b15 | Route to Stadium | 9 | graphe : point 463 |  | Fine veggies |  |
| 521 | mr33b16 | Route to Stadium | 9 | graphe : point 463 |  | Friendship Points × 200 |  |
| 522 | mr33b16 | Route to Stadium | 9 | graphe : point 463 |  | Hyper bar |  |
| 523 | mr33b16 | Route to Stadium | 9 | graphe : point 463 |  | Super water |  |
| 526 | mr33b17 | Route to Stadium | 9 | graphe : point 463 |  | Blue token × 15 |  |
| 527 | mr33b17 | Route to Stadium | 9 | graphe : point 463 |  | Pep boots |  |
| 528 | mr33b17 | Route to Stadium | 9 | graphe : point 463 |  | Prestige Points × 1470 |  |
| 531 | mr33b18 | Route to Stadium | 9 | graphe : point 463 |  | Red token × 20 |  |
| 536 | mr33b19 | Route to Stadium | 9 | graphe : point 463 |  | Final Notebook Vol. 1 |  |
| 537 | mr33b19 | Route to Stadium | 9 | graphe : point 463 |  | Yellow token × 20 |  |
| 541 | mr33b07 | Turtle Stadium Entrance | 9 | graphe : point 465 |  | Exotic bracelet |  |
| 546 | mr28b01 | Entrance | 10 | graphe : point 358 |  | Fast Forward |  |
| 547 | mr28b01 | Entrance | 10 | graphe : point 358 |  | Body Shield |  |
| 551 | mr28b02 | Gathering Place | 10 | graphe : point 358 |  | Blue token × 20 |  |
| 552 | mr28b02 | Gathering Place | 10 | graphe : point 358 |  | Lightning boots |  |
| 553 | mr28b02 | Gathering Place | 10 | graphe : point 358 |  | Final Notebook Vol. 8 |  |
| 561 | mr21b02 | Titanic Stadium | 5 | graphe : point 488 |  | Victory boots |  |
| 562 | mr21b02 | Titanic Stadium | 5 | graphe : point 488 |  | Special bar |  |
| 566 | mr21i01 | Titanic Stadium Hall | 5 | graphe : point 488 |  | Gaudy bracelet |  |
| 567 | mr21i01 | Titanic Stadium Hall | 5 | graphe : point 488 |  | Super water |  |
| 568 | mr21i01 | Titanic Stadium Hall | 5 | graphe : point 488 |  | Bronze power pendant |  |
| 571 | mr21i02 | T Stadium Locker Room | 5 | graphe : point 488 |  | Bronze shield pendant |  |
| 576 | mr09b01 | Deer Park | 5 | région | Map of Nara | Blue token × 10 |  |
| 577 | mr09b01 | Deer Park | 5 | région | Map of Nara | Move It! |  |
| 578 | mr09b01 | Deer Park | 5 | région | Map of Nara | Stylish bracelet |  |
| 581 | mr09b02 | Deer Park - Statue | 5 | cité | Map of Nara | F-Ghost Dance |  |
| 582 | mr09b02 | Deer Park - Statue | 5 | cité | Map of Nara | Assault Shot |  |
| 586 | mr09b03 | Nara - East | 5 | région | Map of Nara | Double Cyclone |  |
| 587 | mr09b03 | Nara - East | 5 | région | Map of Nara | Red token × 10 |  |
| 591 | mr09b04 | Nara - West | 5 | région | Map of Nara | Graft boots |  |
| 596 | mr10b01 | Alpine - School | ? | inconnu | eve36153226 | Whirlwind Cut |  |
| 597 | mr10b01 | Alpine - School | ? | inconnu | eve36153226 | Snow boots |  |
| 598 | mr10b01 | Alpine - School | ? | inconnu | eve36153226 | Blue token × 5 |  |
| 601 | mr10b02 | Alpine - Pitch | ? | inconnu | eve36153226 | Stamina bar |  |
| 602 | mr10b02 | Alpine - Pitch | ? | inconnu | eve36153226 | Utter Gutsiness Bat |  |
| 606 | mr10b03 | Hokkaido - City | ? | inconnu | eve36153226 | Stylish bracelet |  |
| 607 | mr10b03 | Hokkaido - City | ? | inconnu | eve36153226 | Whirlwind |  |
| 608 | mr10b03 | Hokkaido - City | ? | inconnu | eve36153226 | Sports drink |  |
| 609 | mr10b03 | Hokkaido - City | ? | inconnu | eve36153226 | Red token × 5 |  |
| 611 | mr10b05 | Northern Ridge | ? | inconnu | eve36153226 | Freeze Shot |  |
| 612 | mr10b05 | Northern Ridge | ? | inconnu | eve36153226 | Deceptor Dribble |  |
| 613 | mr10b05 | Northern Ridge | ? | inconnu | eve36153226 | Yellow token × 5 |  |
| 616 | mr11b02 | Cloister Divinity | ? | inconnu | eve36150126 | Kung fu gloves |  |
| 617 | mr11b02 | Cloister Divinity | ? | inconnu | eve36150126 | Heavy Mettle |  |
| 618 | mr11b02 | Cloister Divinity | ? | inconnu | eve36150126 | F-Double Dog |  |
| 619 | mr11b02 | Cloister Divinity | ? | inconnu | eve36150126 | Hyper bar |  |
| 621 | mr11b03 | Kyoto - City | ? | inconnu | eve36150126 | Blue token × 10 |  |
| 622 | mr11b03 | Kyoto - City | ? | inconnu | eve36150126 | Red token × 10 |  |
| 623 | mr11b03 | Kyoto - City | ? | inconnu | eve36150126 | Speed Plus |  |
| 626 | mr12b03 | Ehime - City | ? | inconnu | eve36131526 | Yellow token × 15 |  |
| 627 | mr12b03 | Ehime - City | ? | inconnu | eve36131526 | F-Wild Park |  |
| 631 | mr12b06 | Docks | ? | inconnu | eve36131526 | Jet black boots |  |
| 632 | mr12b06 | Docks | ? | inconnu | eve36131526 | Charm Up! |  |
| 633 | mr12b06 | Docks | ? | inconnu | eve36131526 | Royal Redux Ticket |  |
| 636 | mr13b01 | Entrance | ? | inconnu | Map of Naniwa Land | Passion bracelet |  |
| 637 | mr13b01 | Entrance | ? | inconnu | Map of Naniwa Land | Red token × 5 |  |
| 641 | mr13b02 | Naniwa Land Plaza | ? | inconnu | Map of Naniwa Land | Prestige Points × 945 |  |
| 642 | mr13b02 | Naniwa Land Plaza | ? | inconnu | Map of Naniwa Land | F-Super Star 5 |  |
| 643 | mr13b02 | Naniwa Land Plaza | ? | inconnu | Map of Naniwa Land | Defence Plus |  |
| 644 | mr13b02 | Naniwa Land Plaza | ? | inconnu | Map of Naniwa Land | Epsilon Ticket |  |
| 646 | mr13b04 | Osaka - City | ? | inconnu | Map of Osaka | Banana Shot |  |
| 647 | mr13b04 | Osaka - City | ? | inconnu | Map of Osaka | Naniwa boots |  |
| 651 | mr13b05 | Shopping Area | ? | inconnu | Map of Osaka | Ganymede Ray |  |
| 652 | mr13b05 | Shopping Area | ? | inconnu | Map of Osaka | Friendship Points × 65 |  |
| 656 | mr14b01 | Fauxshore | ? | inconnu | Map of Fukuoka | Prestige Points × 1100 |  |
| 657 | mr14b01 | Fauxshore | ? | inconnu | Map of Fukuoka | Super water |  |
| 658 | mr14b01 | Fauxshore | ? | inconnu | Map of Fukuoka | Cool Up! |  |
| 659 | mr14b01 | Fauxshore | ? | inconnu | Map of Fukuoka | F-Aegis |  |
| 661 | mr14b02 | Fukuoka - City | ? | inconnu | Map of Fukuoka | Red token × 15 |  |
| 662 | mr14b02 | Fukuoka - City | ? | inconnu | Map of Fukuoka | Big Fan |  |
| 666 | mr15b01 | Mary Times | ? | inconnu | Map of Okinawa | Recovery |  |
| 667 | mr15b01 | Mary Times | ? | inconnu | Map of Okinawa | Arrow boots |  |
| 668 | mr15b01 | Mary Times | ? | inconnu | Map of Okinawa | Gale Dash |  |
| 669 | mr15b01 | Mary Times | ? | inconnu | Map of Okinawa | Bronze shield pendant |  |
| 671 | mr15b03 | Okinawa - City | ? | inconnu | Map of Okinawa | Table-Turner |  |
| 672 | mr15b03 | Okinawa - City | ? | inconnu | Map of Okinawa | Prestige Points × 770 |  |
| 673 | mr15b03 | Okinawa - City | ? | inconnu | Map of Okinawa | Red token × 10 |  |
| 674 | mr15b03 | Okinawa - City | ? | inconnu | Map of Okinawa | Titanium bracelet |  |
| 676 | mr21i06 | Liocott Airport | 5 | graphe : point 484 |  | Prestige Points × 580 |  |
| 677 | mr21i06 | Liocott Airport | 5 | graphe : point 484 |  | Map of Okinawa |  |
| 681 | mr21b05 | Liocott Hospital | 7 | graphe : point 487 |  | Land Dragon |  |
| 682 | mr21b05 | Liocott Hospital | 7 | graphe : point 487 |  | Wish bracelet |  |
| 686 | mr21i04 | Liocott Hospital | 7 | graphe : point 487 |  | Feather boots |  |
| 691 | mr21i05 | Liocott Hospital | 7 | graphe : point 487 |  | Comeback Kid |  |
| 696 | mr88b01 | Zoolan’s Mansion | 9 | graphe : point 337 |  | Yellow token × 20 |  |
| 697 | mr88b01 | Zoolan’s Mansion | 9 | graphe : point 337 |  | Friendship Points × 160 |  |
| 701 | mr88i01 | Mansion Hallway | 9 | graphe : point 337 |  | Eagle Buster |  |
| 706 | mr01i19 | Gym | 4 | porte à clé |  | Slow-Mo |  |
| 707 | mr01i19 | Gym | 4 | porte à clé |  | Fervour bracelet |  |
| 711 | mr19b03 | Sweet Shop Area | 4 | porte à clé |  | Emperor Penguin No. 3 |  |
| 712 | mr19b03 | Sweet Shop Area | 4 | porte à clé |  | Ticket from the Future |  |
| 716 | mr19i07 | Storage Room | 2 | région |  | Emperor Penguin X |  |
| 717 | mr19i07 | Storage Room | 2 | région |  | Crescent Moon |  |
| 721 | mr15b04 | Lighthouse Top | ? | inconnu |  | Marine boots |  |
| 726 | mr88i10 | Celestial Garden | après la fin | graphe : point 224 |  | F-Pantheon |  |
| 727 | mr88i10 | Celestial Garden | après la fin | graphe : point 224 |  | Tri-Pegasus |  |
| 731 | mr88i11 | Demonic Gate | après la fin | graphe : point 224 |  | F-Pandemonium |  |
| 732 | mr88i11 | Demonic Gate | après la fin | graphe : point 224 |  | Triple Boost |  |
| 736 | mr34b11 | Mt Magnitude | après la fin | graphe : point 224 |  | Fine veggies |  |
| 741 | mr34b12 | Mt Magnitude | après la fin | graphe : point 224 |  | Prestige Points × 4000 |  |
| 746 | mr34b13 | Mt Magnitude | après la fin | graphe : point 224 |  | Red token × 20 |  |
| 751 | mr34b14 | Mt Magnitude | après la fin | graphe : point 224 |  | Blue token × 20 |  |
| 752 | mr34b14 | Mt Magnitude | après la fin | graphe : point 224 |  | Legendary boots |  |
| 756 | mr34b16 | Mt Magnitude | après la fin | graphe : point 224 |  | Yellow token × 20 |  |
| 757 | mr34b16 | Mt Magnitude | après la fin | graphe : point 224 |  | Friendship Points × 480 |  |
| 761 | mr34b17 | Mt Magnitude | après la fin | graphe : point 224 |  | Gold power pendant |  |
| 766 | mr34b18 | Mt Magnitude | après la fin | graphe : point 224 |  | The Galaxy |  |
| 771 | mr34b19 | Mt Magnitude | après la fin | graphe : point 224 |  | Gold shield pendant |  |
| 776 | mr34b20 | Mt Magnitude | après la fin | graphe : point 224 |  | Inazuma-1 Drop |  |
| 781 | mr34i01 | Legendary Land | après la fin | cité |  | Dark Matter |  |
| 782 | mr34i01 | Legendary Land | après la fin | cité |  | Final Notebook Vol. 6 |  |
| 786 | mr88b40 | Future - Residential Area | après la fin | voisin |  | Red token × 20 |  |
| 787 | mr88b40 | Future - Residential Area | après la fin | voisin |  | Special bar |  |
| 791 | mr88b42 | Future - Laboratory | après la fin | voisin |  | Prestige Points × 4200 |  |
| 801 | mr35b12 | Sewer | après la fin | voisin |  | Omega Hand |  |
| 802 | mr35b12 | Sewer | après la fin | voisin |  | Almighty Cannon |  |
| 811 | mr88i24 | Canon’s House | ? | inconnu |  | Blue token × 20 |  |
| 816 | mr16b01 | Forest Entrance | après la fin | voisin | eve36131626 | Bikers boots |  |
| 817 | mr16b01 | Forest Entrance | après la fin | voisin | eve36131626 | Fine veggies |  |
| 821 | mr16b03 | Road To Lab | après la fin | voisin | eve36131626 | Road Roller |  |
| 826 | mr16b06 | Road To Lab | après la fin | voisin | eve36131626 | Wrath boots |  |
| 831 | mr16b07 | Road To Lab | après la fin | voisin | eve36131626 | Yellow token × 10 |  |
| 836 | mr16b10 | Road To Lab | après la fin | voisin | eve36131626 | Lightning Sprint |  |
| 841 | mr16b11 | Road To Lab | après la fin | voisin | eve36131626 | Prestige Points × 1650 |  |
| 846 | mr16b13 | Road To Lab | après la fin | voisin | eve36131626 | Blue token × 10 |  |
| 851 | mr16b15 | Road To Lab | après la fin | voisin | eve36131626 | Special bar |  |
| 856 | mr16b17 | Road To Lab | après la fin | voisin | eve36131626 | Old pin badge |  |
| 861 | mr16b22 | Forest Maze | après la fin | après la fin | eve36131626 | Dual Smash |  |
| 866 | mr16b24 | Forest Maze | après la fin | après la fin | eve36131626 | Lightning boots |  |
| 871 | mr16b26 | Forest Maze | après la fin | après la fin | eve36131626 | Red token × 10 |  |
| 876 | mr16b28 | Forest Maze | après la fin | après la fin | eve36131626 | Pep boots |  |
| 881 | mr16b30 | Forest Maze | après la fin | après la fin | eve36131626 | Silver shield pendant |  |
| 886 | mr16b32 | Forest Maze | après la fin | après la fin | eve36131626 | Speed Plus |  |
| 891 | mr16b34 | Forest Maze | après la fin | après la fin | eve36131626 | Inazuma bracelet |  |
| 896 | mr16b36 | Forest Maze | après la fin | après la fin | eve36131626 | Dual Strike |  |
| 901 | mr16b37 | Forest Maze | après la fin | après la fin | eve36131626 | Silver power pendant |  |
| 906 | mr16b40 | Deep Forest Cave | après la fin | après la fin | eve36131626 | Maize boots |  |
| 907 | mr16b40 | Deep Forest Cave | après la fin | après la fin | eve36131626 | Forest gloves |  |
| 908 | mr16b40 | Deep Forest Cave | après la fin | après la fin | eve36131626 | F-Free March |  |
| 911 | mr16i05 | Alius Crystal Room | ? | inconnu |  | Legendary Wolf |  |
| 916 | mr16i06 | Alius Academy Pitch | ? | inconnu |  | Silver shield pendant |  |
| 917 | mr16i06 | Alius Academy Pitch | ? | inconnu |  | Space boots |  |
| 921 | mr16i07 | Laboratory Car Park | ? | inconnu | eve36155826 | Friendship Points × 230 |  |
| 922 | mr16i07 | Laboratory Car Park | ? | inconnu | eve36155826 | Lucky bracelet |  |
| 926 | mr16i09 | Alius Crystal Room | ? | inconnu |  | Planet Shield |  |
| 927 | mr16i09 | Alius Crystal Room | ? | inconnu |  | Prestige Points × 3000 |  |
| 931 | mr16i10 | Laboratory GF | ? | inconnu |  | Never Give Up |  |
| 936 | mr16i12 | Laboratory GF | ? | inconnu |  | Blue token × 15 |  |
| 941 | mr16i13 | Laboratory 1F | ? | inconnu |  | Planet boots |  |
| 946 | mr16i17 | Laboratory 1F | ? | inconnu |  | Yellow token × 15 |  |
| 951 | mr16i18 | Laboratory 1F | ? | inconnu |  | Macro gloves |  |
| 952 | mr16i18 | Laboratory 1F | ? | inconnu |  | Wormhole |  |
| 956 | mr16i19 | Laboratory 1F | ? | inconnu |  | Special drink |  |
| 961 | mr16i20 | Laboratory 2F | ? | inconnu |  | Fine veggies |  |
| 966 | mr16i24 | Laboratory 2F | ? | inconnu |  | Silver power pendant |  |
| 971 | mr16i27 | Laboratory 2F | ? | inconnu |  | Scorched boots |  |
| 976 | mr16i28 | Laboratory 2F | ? | inconnu |  | Red token × 15 |  |
| 977 | mr16i28 | Laboratory 2F | ? | inconnu |  | Cosmic Blast |  |
| 981 | mr16i29 | Laboratory 2F | ? | inconnu |  | Exotic bracelet |  |
| 986 | mr16i30 | Laboratory 3F | ? | inconnu |  | Old pin badge |  |
| 991 | mr16i38 | Laboratory 3F | ? | inconnu |  | Frozen boots |  |
| 996 | mr16i39 | Laboratory 3F | ? | inconnu |  | Power Element |  |
| 1001 | mr16i40 | Laboratory 3F | ? | inconnu |  | Cosmos bracelet |  |

## Objets clés et accès

Sources : portes `0x4021` des scripts de carte (clé = argument 22) ; scripts lancés quand on utilise un objet du sac (`eve35500001`–`35500021`, C20) ; commandes d'inventaire `0x404B` / `0x404C` (donne), `0x409D` (compte), `0x40A5` (retire) ; coffres et boutiques. Les scripts de débogage (`eve39…`) sont ignorés.

### Portes fermées à clé (4)

| Porte | Clé | Coffres derrière | D'où vient la clé |
|---|---|---|---|
| mr16i07 (Laboratory Car Park) → mr16i10 (Laboratory GF) | Laboratory key | 911, 916, 917, 926, 927, 931, 936, 941, 946, 951, 952, 956, 961, 966, 971, 976, 977, 981, 986, 991, 996, 1001 | ? |
| mr19b02 (Raimon Gym) → mr19b03 (Sweet Shop Area) | Sweet shop key | 711, 712 | boutique 3 (Kool Kit - Inazuma) |
| mr19b02 (Raimon Gym) → mr01i19 (Gym) | Gym key | 706, 707 | ? |
| mr19i08 (Club Room) → mr19i07 (Storage Room) | Club room key | 716, 717 | boutique 3 (Kool Kit - Inazuma) |

### Objets à utiliser depuis le sac (20)

| Objet | Script | Effet | Condition | Message | D'où il vient |
|---|---|---|---|---|---|
| Map of Osaka (31) | eve35500001 | ouvre la région 6 (carte du Japon) |  | You can now go to Osaka. | coffre 177 (mr20b06, ch. 3) |
| Map of Naniwa Land (32) | eve35500002 | ouvre la région 6 (carte du Japon) |  | You can now go to Naniwa Land. | boutique 36 (G-Mart - Nara) |
| Map of Nara (33) | eve35500003 | ouvre la région 2 (carte du Japon) |  | You can now go to Nara. | coffre 181 (mr02b02, ch. 4) |
| Map of Okinawa (34) | eve35500004 | ouvre la région 8 (carte du Japon) |  | You can now go to Okinawa. | coffre 677 (mr21i06, ch. 5) |
| Map of Fukuoka (35) | eve35500005 | ouvre la région 7 (carte du Japon) |  | You can now go to Fukuoka. | boutique 22 (Magic Moves - Brazilian Camp) |
| Warriors’ Pride (36) | eve35500006 | parcours de compétition, équipe(s) 3 |  | What is this? Such fierce fervour!\nSuch eager emotion! The intense\nheat of ambition engu | ? |
| Memories of Asia (37) | eve35500007 | parcours de compétition, équipe(s) 9 |  | Your mind is flooded with memories of Asia!\nSomething has changed on the Extra\nCompetiti | ? |
| Royal Redux Ticket (38) | eve35500008 | parcours de compétition, équipe(s) 2 | étape ≥ 50000 | Something has changed on the\nExtra Competition Route under\nRaimon Junior High! | coffre 633 (mr12b06, ch. ?) |
| Zeus Ticket (39) | eve35500009 | parcours de compétition, équipe(s) 3 | étape ≥ 50000 | Something has changed on the\nExtra Competition Route underneath\nRaimon Junior High! | boutique 22 (Magic Moves - Brazilian Camp) |
| Fallen Zeus Ticket (40) | eve35500010 | parcours de compétition, équipe(s) 4 | étape ≥ 50000 | Something has changed on the\nExtra Competition Route underneath\nRaimon Junior High! | boutique 4 (Merchant - FF Stadium) |
| Gemini Ticket (41) | eve35500011 | parcours de compétition, équipe(s) 7 | étape ≥ 50000 | Something has changed on the\nExtra Competition Route underneath\nRaimon Junior High! | coffre 132 (mr08b01, ch. ?) |
| Epsilon Ticket (42) | eve35500012 | parcours de compétition, équipe(s) 8 | étape ≥ 50000 | Something has changed on the\nExtra Competition Route underneath\nRaimon Junior High! | coffre 644 (mr13b02, ch. ?) |
| Advanced Epsilon Ticket (43) | eve35500013 | parcours de compétition, équipe(s) 9 | étape ≥ 50000 | Something has changed on the\nExtra Competition Route underneath\nRaimon Junior High! | ? |
| Genesis Ticket (44) | eve35500014 | parcours de compétition, équipe(s) 10 | étape ≥ 50000 | Something has changed on the\nExtra Competition Route underneath\nRaimon Junior High! | boutique 4 (Merchant - FF Stadium) |
| Ticket from the Future (45) | eve35500015 | parcours de compétition, équipe(s) 11 | étape ≥ 110200 | Something has changed on the\nExtra Competition Route underneath\nRaimon Junior High! | coffre 712 (mr19b03, ch. 4) |
| Ticket of Darkness (47) | eve35500017 |  |  | Something has changed on one of\nthe Competition Routes! | boutique 3 (Kool Kit - Inazuma) |
| Concert Ticket (48) | eve35500018 |  |  | What an incredible noise!\nIt sounds like a concert’s just started... | coffre 477 (mr32b17, ch. 8) |
| Inazuma Ticket (49) | eve35500019 |  |  | Where’s that cheering coming from?\nSomething has changed on one of\nthe Competition Route | coffre 16 (mr19i02, ch. après la fin) |
| Allstars Ticket (50) | eve35500020 |  |  | Where’s that cheering coming from?\nSomething has changed on one of\nthe Competition Route | boutique 3 (Kool Kit - Inazuma) |
| Card Ticket (51) | eve35500021 |  |  | Huh?\nSomething has changed on one of\nthe Competition Routes! | ? |

### Autres objets clés et objets de l'histoire (28)

| Objet | Catégorie | Scripts | D'où il vient |
|---|---|---|---|
| Final Notebook Vol. 1 (52) | objet de l'histoire | aucun script | coffre 536 (mr33b19, ch. 9) |
| Final Notebook Vol. 2 (53) | objet de l'histoire | aucun script | ? |
| Final Notebook Vol. 3 (54) | objet de l'histoire | aucun script | ? |
| Final Notebook Vol. 4 (55) | objet de l'histoire | aucun script | ? |
| Final Notebook Vol. 5 (56) | objet de l'histoire | aucun script | ? |
| Final Notebook Vol. 6 (57) | objet de l'histoire | aucun script | coffre 782 (mr34i01, ch. après la fin) |
| Final Notebook Vol. 7 (58) | objet de l'histoire | aucun script | ? |
| Final Notebook Vol. 8 (59) | objet de l'histoire | aucun script | coffre 553 (mr28b02, ch. 10) |
| Final Notebook Vol. 9 (60) | objet de l'histoire | aucun script | coffre 22 (mr19i04, ch. après la fin) |
| Final Notebook Vol. 10 (61) | objet de l'histoire | donne : 32081300 | eve32081300 (ch. 8) |
| Final Notebook Vol. 11 (62) | objet de l'histoire | aucun script | ? |
| Canon’s communicator (63) | objet de l'histoire | donne : 32112000 | eve32112000 |
| Club room key (77) | objet clé | aucun script | boutique 3 (Kool Kit - Inazuma) |
| Gym key (78) | objet clé | aucun script | ? |
| Sweet shop key (79) | objet clé | aucun script | boutique 3 (Kool Kit - Inazuma) |
| Laboratory key (80) | objet clé | aucun script | ? |
| Canon’s house key (84) | objet clé | donne : 32112100 | eve32112100 |
| Tunnel key (85) | objet clé | donne : 32112200 | eve32112200 |
| Key of Legends (86) | objet clé | donne : 32110300 | eve32110300 |
| Additional proof (87) | objet clé | retire : 32091550 | ? |
| Incriminating evidence (88) | objet clé | retire : 32090550, 32090800, 32091200 | ? |
| Quagmire’s move manuals (89) | objet clé | donne : 32040500; retire : 32041600 | eve32040500 (ch. 4) |
| Healing herb (90) | objet clé | retire : 35130483 | ? |
| Shadow lizard (91) | objet clé | aucun script | ? |
| Old pin badge (96) | objet clé | donne : 32051300; compte : 35130484 | coffre 266 (mr23b01, ch. 5); coffre 413 (mr31b12, ch. 7); coffre 466 (mr32b15, ch. 8); coffre 856 (mr16b17, ch. après la fin); coffre 986 (mr16i30, ch. ?); eve32051300 (ch. 5) |
| Red token (97) | objet clé | aucun script | coffre 1 (mr07b03, ch. 1); coffre 62 (mr02b07, ch. 1); coffre 76 (mr02b10, ch. 1); coffre 176 (mr20b06, ch. 3); coffre 236 (mr21b03, ch. 5); coffre 281 (mr29b11, ch. 5) |
| Blue token (98) | objet clé | aucun script | coffre 43 (mr02b04, ch. 1); coffre 146 (mr20b04, ch. 2); coffre 206 (mr01i29, ch. 4); coffre 222 (mr19i05, ch. 1); coffre 301 (mr29b15, ch. 5); coffre 316 (mr24b02, ch. 8) |
| Yellow token (99) | objet clé | aucun script | coffre 4 (mr07b03, ch. 1); coffre 86 (mr02b12, ch. 1); coffre 141 (mr20i01, ch. 1); coffre 151 (mr20b05, ch. 2); coffre 192 (mr01b07, ch. 4); coffre 211 (mr19b02, ch. 4) |

## Carte générale

Source : script `eve35010100` (un cas `0x600D` par point, `0x4019` = carte d'arrivée), C22. Point p → région (p − 1) // 21. **Chaque point s'ouvre à part** : `0x4054 (p, p, x)`, souvent par une petite fonction du script (C87). Chapitre = celui où le point est ouvert pour de bon. « Ouvert par » : objet utilisé depuis le sac (C20) ou capitaine battu (`eve36…`, parcours « Exhibition Route »).

| Région | Point | Cartes d'arrivée | Lieu | Chapitre (histoire) | Ouvert par |
|---|---|---|---|---|---|
| 1 | 22 | mr07b03 | Raimon Gate | 1 |  |
| 1 | 23 | mr02b02 | Tower | 4 |  |
| 1 | 24 | mr02b04 | River Bank | 1 |  |
| 1 | 25 | mr02b08 | Shopping Area | 1 |  |
| 1 | 26 | mr02b05 | Mark’s Street | 1 |  |
| 1 | 27 | mr02b07 | Inazuma Station |  | eve36112526 |
| 1 | 28 | mr03b01 | Royal Academy |  | eve36135626 |
| 1 | 29 | mr08b01 | Umbrella Junior High |  | eve36112626 |
| 1 | 30 | mr01b07 | Inazuma Hospital | 4 |  |
| 1 | 31 | mr02b15 | Hidden Hill | 2 |  |
| 2 | 43 | mr09b03 | Nara - East |  | Map of Nara |
| 2 | 44 | mr09b01 | Deer Park |  | Map of Nara |
| 2 | 45 | mr09b05 |  |  | ? |
| 3 | 64 | mr10b03 | Hokkaido - City |  | eve36153226 |
| 3 | 65 | mr10b01 | Alpine - School |  | eve36153226 |
| 3 | 66 | mr10b05 | Northern Ridge |  | eve36153226 |
| 4 | 85 | mr11b03 | Kyoto - City |  | eve36150126 |
| 4 | 86 | mr11b02 | Cloister Divinity |  | eve36150126 |
| 5 | 106 | mr12b03 | Ehime - City |  | eve36131526 |
| 5 | 107 | mr12b06 | Docks |  | eve36131526 |
| 6 | 127 | mr13b04 | Osaka - City |  | Map of Osaka |
| 6 | 128 | mr13b01 | Entrance |  | Map of Naniwa Land |
| 7 | 148 | mr14b02 | Fukuoka - City |  | Map of Fukuoka |
| 7 | 149 | mr14b01 | Fauxshore |  | Map of Fukuoka |
| 8 | 169 | mr15b03 | Okinawa - City |  | Map of Okinawa |
| 8 | 170 | mr15b01 | Mary Times |  | Map of Okinawa |
| 9 | 190 | mr20b06 | Near Hobbes’s Hut | 3 |  |
| 9 | 191 | mr20b04 | FF Stadium Entrance | 2 |  |
| 9 | 192 | mr20b01 | Tokyo International Airport | 1 |  |
| 9 | 193 | mr20b05 | Football Federation Building | 2 |  |
| 10 | 224 | mr34b01 | Mt Magnitude Entrance | après la fin |  |
| 11 | 232 | mr22b01 | Shopping Area | 5 |  |
| 11 | 233 | mr22b02 | Dormitory | 5 |  |
| 12 | 253 | mr23b01 | Fountain Street | 5 |  |
| 12 | 254 | mr23b02 | Empty Plot | 5 |  |
| 13 | 274 | mr24b01 | Main Street | 8 |  |
| 13 | 275 | mr24b02 | Park | 8 |  |
| 13 | 276 | mr24b04 | Football Pitch | 8 |  |
| 14 | 295 | mr25b03 | Y-Junction | 6 |  |
| 14 | 296 | mr25b01 | Main Street | 6 |  |
| 14 | 297 | mr25b02 | Statue Square | 6 |  |
| 15 | 316 | mr26b01 | Entrance | 7 |  |
| 15 | 317 | mr26b02 | Station | 7 |  |
| 15 | 318 | mr26b03 | Scrapyard | 7 |  |
| 16 | 337 | mr27b01 | Main Street | 9 |  |
| 16 | 338 | mr27b02 | Back Alley | 9 |  |
| 16 | 339 | mr27b03 | Side Street | 9 |  |
| 17 | 358 | mr28b01 | Entrance | 10 |  |
| 17 | 359 | mr28b02 | Gathering Place | 10 |  |
| 18 | 379 | mr29b05 | Port Hydra | 5 |  |
| 18 | 380 | mr29b11 | Route to Stadium | 5 |  |
| 18 | 381 | mr29b04 | Hydra Stadium Entrance | 5 |  |
| 19 | 400 | mr30b06 | Port Wildcat | 6 |  |
| 19 | 401 | mr30b11 | Route to Stadium | 6 |  |
| 19 | 402 | mr30b05 | Wildcat Stadium Entrance | 6 |  |
| 20 | 421 | mr31b06 | Port Peacock | 7 |  |
| 20 | 422 | mr31b11 | Route to Stadium | 7 |  |
| 20 | 423 | mr31b05 | Peacock Stadium Entrance | 7 |  |
| 21 | 442 | mr32b07 | Port Condor | 8 |  |
| 21 | 443 | mr32i01 | Condor Stadium | 8 |  |
| 22 | 463 | mr33b08 | Port Turtle | 9 |  |
| 22 | 464 | mr33b13 | Route to Stadium | 9 |  |
| 22 | 465 | mr33b07 | Turtle Stadium Entrance | 9 |  |
| 23 | 484 | mr21b01 | Liocott Airport | 5 |  |
| 23 | 485 | mr21b03 | Port Liocott | 5 |  |
| 23 | 486 | mr21b04 | Central Park | 5 |  |
| 23 | 487 | mr21b05 | Liocott Hospital | 7 |  |
| 23 | 488 | mr21b02 | Titanic Stadium | 5 |  |
| 24 | 505 | mr16i07 | Laboratory Car Park |  | eve36155826 |
| 24 | 506 | mr16b01, mr99i03 | Forest Entrance |  | eve36131626 |

## Cartes

Source : paquet `mr` (`mrXXyYY.mbld`, C17) ; nom du lieu = texte du repère de mini-carte `0x4037` des scripts `eve` ; sorties `0x4027` et portes `0x4021` (24 arguments, clé = argument 22). Chapitre : par le graphe d'abord (« graphe : point p » = atteinte sans clé depuis un point de la carte générale ouvert par l'histoire, C23, C87), sinon par les citations (C19). « Exige » : ce qui ouvre ce point quand l'histoire ne l'ouvre pas.

| Carte | Lieu | Chapitre | Source | Exige | Mène à |
|---|---|---|---|---|---|
| mr01b07 | Inazuma Hospital | 4 | graphe : point 30 |  | mr01i29 |
| mr01i19 | Gym | 4 | porte à clé |  | mr19b02 |
| mr01i27 | Hospital 2F | 4 | graphe : point 30 |  | mr07i03 |
| mr01i29 | Hospital Reception | 4 | graphe : point 30 |  | mr01b07, mr07i03 |
| mr02b02 | Tower | 4 | graphe : point 23 |  | mr01i02, mr02b13, mr02i11 |
| mr02b03 | River Bank Pitch | 1 | graphe : point 24 |  | mr02b04 |
| mr02b04 | River Bank | 1 | graphe : point 24 |  | mr02b03 |
| mr02b05 | Mark’s Street | 1 | graphe : point 26 |  | mr02i12 |
| mr02b07 | Inazuma Station | 1 | graphe : point 25 |  | mr02i13, mr02i14, mr04b01, mr06b01 |
| mr02b08 | Shopping Area | 1 | graphe : point 25 |  | mr02b09, mr02b11, mr02i01, mr02i02, mr02i03, mr02i04, mr02i08 |
| mr02b09 | Shopping Arcade | 1 | graphe : point 25 |  | mr02b07, mr02b08, mr02b10, mr02i05, mr02i06, mr02i07 |
| mr02b10 | Warehouse Area | 1 | graphe : point 25 |  | mr02b09 |
| mr02b11 | Entertainment Alley | 1 | graphe : point 25 |  | mr02b08, mr02b12 |
| mr02b12 | Shopping Area Pitch | 1 | graphe : point 25 |  | mr02b11 |
| mr02b13 | Tower Top | 4 | graphe : point 23 |  | mr02b02 |
| mr02b15 | Hidden Hill | 2 | graphe : point 31 |  |  |
| mr02i01 | G-Mart | 1 | graphe : point 25 |  | mr02b08 |
| mr02i02 | Kool Kit | 1 | graphe : point 25 |  | mr02b08 |
| mr02i03 | Chemist | 1 | graphe : point 25 |  | mr02b08 |
| mr02i04 | Model Shop | 1 | graphe : point 25 |  | mr02b08 |
| mr02i05 | Rai Rai Noodles | 1 | graphe : point 25 |  | mr02b09 |
| mr02i06 | Game Shop | 1 | graphe : point 25 |  | mr02b09 |
| mr02i07 | Kool Kit | 1 | graphe : point 25 |  | mr02b09 |
| mr02i08 | Maid Café | 1 | graphe : point 25 |  | mr02b08 |
| mr02i11 | Tower Hut | 4 | graphe : point 23 |  | mr02b02 |
| mr02i12 | Mark’s House | 1 | graphe : point 26 |  | mr02b05, mr07i02 |
| mr02i13 | G-Mart | 1 | graphe : point 25 |  | mr02b07 |
| mr02i14 | Chemist | 1 | graphe : point 25 |  | mr02b07 |
| mr03b01 | Royal Academy | ? | inconnu | eve36135626 | mr03i01 |
| mr03i01 | Royal Academy Gate | ? | inconnu | eve36135626 | mr03b01 |
| mr07b03 | Raimon Gate | 1 | graphe : point 22 |  | mr19b01, mr19b02, mr19i01, mr19i03 |
| mr07i01 | Governor’s Bunker | 1 | région |  | mr19i08 |
| mr07i02 | Mark’s Room | 1 | graphe : point 26 |  | mr02i12 |
| mr07i03 | Hospital 1F | 4 | graphe : point 30 |  | mr01i27, mr01i29 |
| mr07i06 | Outside Bunker | 1 | région |  | mr07i01, mr19i08 |
| mr08b01 | Umbrella Junior High | ? | inconnu | eve36112626 | mr00b01 |
| mr09b01 | Deer Park | 5 | région | Map of Nara | mr09b02, mr09b04 |
| mr09b02 | Deer Park - Statue | 5 | cité | Map of Nara | mr09b01 |
| mr09b03 | Nara - East | 5 | région | Map of Nara | mr09b04, mr09i01, mr09i03 |
| mr09b04 | Nara - West | 5 | région | Map of Nara | mr09b01, mr09b03, mr09i02 |
| mr09i01 | Magic Moves | 5 | région | Map of Nara | mr09b03 |
| mr09i02 | G-Mart | 5 | région | Map of Nara | mr09b04 |
| mr09i03 | Kool Kit | 5 | région | Map of Nara | mr09b03 |
| mr10b01 | Alpine - School | ? | inconnu | eve36153226 | mr10b02 |
| mr10b02 | Alpine - Pitch | ? | inconnu | eve36153226 | mr10b01, mr10b05 |
| mr10b03 | Hokkaido - City | ? | inconnu | eve36153226 | mr10i01, mr10i02, mr10i03 |
| mr10b05 | Northern Ridge | ? | inconnu | eve36153226 | mr10b02 |
| mr10i01 | Magic Moves | ? | inconnu | eve36153226 | mr10b03 |
| mr10i02 | G-Mart | ? | inconnu | eve36153226 | mr10b03 |
| mr10i03 | Kool Kit | ? | inconnu | eve36153226 | mr10b03 |
| mr11b02 | Cloister Divinity | ? | inconnu | eve36150126 |  |
| mr11b03 | Kyoto - City | ? | inconnu | eve36150126 | mr11i02, mr11i03 |
| mr11i02 | G-Mart | ? | inconnu | eve36150126 | mr11b03 |
| mr11i03 | Kool Kit | ? | inconnu | eve36150126 | mr11b03 |
| mr12b03 | Ehime - City | ? | inconnu | eve36131526 | mr12i01, mr12i02 |
| mr12b06 | Docks | ? | inconnu | eve36131526 |  |
| mr12i01 | Magic Moves | ? | inconnu | eve36131526 | mr12b03 |
| mr12i02 | G-Mart | ? | inconnu | eve36131526 | mr12b03 |
| mr13b01 | Entrance | ? | inconnu | Map of Naniwa Land | mr13b02 |
| mr13b02 | Naniwa Land Plaza | ? | inconnu | Map of Naniwa Land | mr13b01 |
| mr13b04 | Osaka - City | ? | inconnu | Map of Osaka | mr13b05, mr13i02 |
| mr13b05 | Shopping Area | ? | inconnu | Map of Osaka | mr13b04, mr13i01, mr13i03, mr13i04 |
| mr13i01 | Magic Moves | ? | inconnu | Map of Osaka | mr13b05 |
| mr13i02 | G-Mart | ? | inconnu | Map of Osaka | mr13b04 |
| mr13i03 | Kool Kit | ? | inconnu | Map of Osaka | mr13b05 |
| mr13i04 | Pancake Café | ? | inconnu | Map of Osaka | mr13b05 |
| mr14b01 | Fauxshore | ? | inconnu | Map of Fukuoka |  |
| mr14b02 | Fukuoka - City | ? | inconnu | Map of Fukuoka | mr14i01, mr14i03 |
| mr14i01 | Magic Moves | ? | inconnu | Map of Fukuoka | mr14b02 |
| mr14i03 | Kool Kit | ? | inconnu | Map of Fukuoka | mr14b02 |
| mr15b01 | Mary Times | ? | inconnu | Map of Okinawa |  |
| mr15b03 | Okinawa - City | ? | inconnu | Map of Okinawa | mr15i01, mr15i02, mr15i03 |
| mr15b04 | Lighthouse Top | ? | inconnu |  | mr15i05 |
| mr15i01 | Magic Moves | ? | inconnu | Map of Okinawa | mr15b03 |
| mr15i02 | G-Mart | ? | inconnu | Map of Okinawa | mr15b03 |
| mr15i03 | Kool Kit | ? | inconnu | Map of Okinawa | mr15b03 |
| mr15i05 | Lighthouse GF | ? | inconnu |  | mr15b03, mr15b04, mr15i06 |
| mr15i06 | Lighthouse Hut | ? | inconnu |  | mr15i05 |
| mr16b01 | Forest Entrance | après la fin | voisin | eve36131626 | mr16b02, mr16b19, mr16b20 |
| mr16b02 | Road To Lab | après la fin | voisin | eve36131626 | mr16b01, mr16b03, mr16b04 |
| mr16b03 | Road To Lab | après la fin | voisin | eve36131626 | mr16b02, mr16b04 |
| mr16b04 | Road To Lab | après la fin | voisin | eve36131626 | mr16b02, mr16b03, mr16b05, mr16b07, mr16b12 |
| mr16b05 | Road To Lab | après la fin | voisin | eve36131626 | mr16b04, mr16b06, mr16b08 |
| mr16b06 | Road To Lab | après la fin | voisin | eve36131626 | mr16b05 |
| mr16b07 | Road To Lab | après la fin | voisin | eve36131626 | mr16b04 |
| mr16b08 | Road To Lab | après la fin | voisin | eve36131626 | mr16b05, mr16b09 |
| mr16b09 | Road To Lab | après la fin | voisin | eve36131626 | mr16b08, mr16b10, mr16b11 |
| mr16b10 | Road To Lab | après la fin | voisin | eve36131626 | mr16b09 |
| mr16b11 | Road To Lab | après la fin | voisin | eve36131626 | mr16b09, mr16b12, mr16b14, mr16b15 |
| mr16b12 | Road To Lab | après la fin | voisin | eve36131626 | mr16b04, mr16b11, mr16b13 |
| mr16b13 | Road To Lab | après la fin | voisin | eve36131626 | mr16b12 |
| mr16b14 | Road To Lab | après la fin | voisin | eve36131626 | mr16b11 |
| mr16b15 | Road To Lab | après la fin | voisin | eve36131626 | mr16b11, mr16b16 |
| mr16b16 | Road To Lab | après la fin | voisin | eve36131626 | mr16b15, mr16b17, mr16b18, mr16b19 |
| mr16b17 | Road To Lab | après la fin | voisin | eve36131626 | mr16b16 |
| mr16b18 | Road To Lab | après la fin | voisin | eve36131626 | mr16b16 |
| mr16b19 | Road To Lab | après la fin | voisin | eve36131626 | mr16b01, mr16b16 |
| mr16b20 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b01, mr16b21, mr16b23 |
| mr16b21 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b20, mr16b22 |
| mr16b22 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b21 |
| mr16b23 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b20, mr16b23, mr16b25 |
| mr16b24 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b25 |
| mr16b25 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b23, mr16b24, mr16b26 |
| mr16b26 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b25, mr16b26, mr16b27 |
| mr16b27 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b26, mr16b29 |
| mr16b28 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b29 |
| mr16b29 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b27, mr16b28, mr16b30, mr16b31 |
| mr16b30 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b29, mr16b30 |
| mr16b31 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b29, mr16b32, mr16b33 |
| mr16b32 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b31 |
| mr16b33 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b31, mr16b33, mr16b34 |
| mr16b34 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b33, mr16b35 |
| mr16b35 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b34, mr16b35, mr16b36, mr16b37 |
| mr16b36 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b35 |
| mr16b37 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b35, mr16b37, mr16b38 |
| mr16b38 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b37, mr16b38, mr16b39 |
| mr16b39 | Forest Maze | après la fin | après la fin | eve36131626 | mr16b38, mr16b40 |
| mr16b40 | Deep Forest Cave | après la fin | après la fin | eve36131626 | mr16b39 |
| mr16i05 | Alius Crystal Room | ? | inconnu |  | mr16i09, mr16i20 |
| mr16i06 | Alius Academy Pitch | ? | inconnu |  | mr16i33 |
| mr16i07 | Laboratory Car Park | ? | inconnu | eve36155826 | mr16i10 (clé 80) |
| mr16i09 | Alius Crystal Room | ? | inconnu |  | mr16i05 |
| mr16i10 | Laboratory GF | ? | inconnu |  | mr16i07, mr16i11, mr16i12, mr16i13 |
| mr16i11 | Laboratory GF | ? | inconnu |  | mr16i10 |
| mr16i12 | Laboratory GF | ? | inconnu |  | mr16i10 |
| mr16i13 | Laboratory 1F | ? | inconnu |  | mr16i10, mr16i14, mr16i15, mr16i17, mr16i18, mr16i19, mr16i20 |
| mr16i14 | Laboratory 1F | ? | inconnu |  | mr16i13, mr16i16 |
| mr16i15 | Laboratory 1F | ? | inconnu |  | mr16i13 |
| mr16i16 | Laboratory 1F | ? | inconnu |  | mr16i14, mr16i25 |
| mr16i17 | Laboratory 1F | ? | inconnu |  | mr16i13 |
| mr16i18 | Laboratory 1F | ? | inconnu |  | mr16i13 |
| mr16i19 | Laboratory 1F | ? | inconnu |  | mr16i13 |
| mr16i20 | Laboratory 2F | ? | inconnu |  | mr16i05, mr16i13, mr16i21, mr16i22, mr16i26, mr16i29, mr16i30 |
| mr16i21 | Laboratory 2F | ? | inconnu |  | mr16i20 |
| mr16i22 | Laboratory 2F | ? | inconnu |  | mr16i20, mr16i27 |
| mr16i23 | Laboratory 2F | ? | inconnu |  | mr16i31, mr16i33 |
| mr16i24 | Laboratory 2F | ? | inconnu |  | mr16i32 |
| mr16i25 | Laboratory 2F | ? | inconnu |  | mr16i16, mr16i28 |
| mr16i26 | Laboratory 2F | ? | inconnu |  | mr16i20 |
| mr16i27 | Laboratory 2F | ? | inconnu |  | mr16i22 |
| mr16i28 | Laboratory 2F | ? | inconnu |  | mr16i25 |
| mr16i29 | Laboratory 2F | ? | inconnu |  | mr16i20 |
| mr16i30 | Laboratory 3F | ? | inconnu |  | mr16i20, mr16i34, mr16i35, mr16i36, mr16i37, mr16i38, mr16i39 |
| mr16i31 | Laboratory 3F | ? | inconnu |  | mr16i23, mr16i36, mr16i40 |
| mr16i32 | Laboratory 3F | ? | inconnu |  | mr16i24, mr16i34 |
| mr16i33 | Laboratory 3F | ? | inconnu |  | mr16i06, mr16i23 |
| mr16i34 | Laboratory 3F | ? | inconnu |  | mr16i30, mr16i32 |
| mr16i35 | Laboratory 3F | ? | inconnu |  | mr16i30 |
| mr16i36 | Laboratory 3F | ? | inconnu |  | mr16i30, mr16i31 |
| mr16i37 | Laboratory 3F | ? | inconnu |  | mr16i30 |
| mr16i38 | Laboratory 3F | ? | inconnu |  | mr16i30 |
| mr16i39 | Laboratory 3F | ? | inconnu |  | mr16i30 |
| mr16i40 | Laboratory 3F | ? | inconnu |  | mr16i31 |
| mr17d01 | Training Facility | ? | inconnu |  | mr17d01, mr17d07 |
| mr17d02 | Training Facility | ? | inconnu |  | mr17d02, mr17d08 |
| mr17d03 | Training Facility | ? | inconnu |  | mr17d03, mr17d09 |
| mr17d04 | Training Facility | ? | inconnu |  | mr17d04, mr17d10 |
| mr17d05 | Training Facility | ? | inconnu |  | mr17d05, mr17d11 |
| mr17d06 | Training Facility | ? | inconnu |  | mr17d06, mr17d12 |
| mr17d07 | Training Facility | ? | inconnu |  |  |
| mr17d08 | Training Facility | ? | inconnu |  |  |
| mr17d09 | Training Facility | ? | inconnu |  |  |
| mr17d10 | Training Facility | ? | inconnu |  |  |
| mr17d11 | Training Facility | ? | inconnu |  |  |
| mr17d12 | Training Facility | ? | inconnu |  |  |
| mr17d91 | New Training Facility | ? | inconnu |  | mr17d91, mr17d93 |
| mr17d92 | New Training Facility | ? | inconnu |  | mr17d92, mr17d94 |
| mr17d93 | New Training Facility | ? | inconnu |  |  |
| mr17d94 | New Training Facility | ? | inconnu |  |  |
| mr19b01 | Raimon Club Room | 1 | graphe : point 22 |  | mr07b03, mr19i03, mr19i08 |
| mr19b02 | Raimon Gym | 4 | graphe : point 22, passage fermé avant |  | mr01i19 (clé 78), mr07b03, mr19b03 (clé 79) |
| mr19b03 | Sweet Shop Area | 4 | porte à clé |  | mr19b02, mr19i06 |
| mr19i01 | Main Building GF | après la fin | graphe : point 22, passage fermé avant |  | mr07b03, mr19i02 |
| mr19i02 | Main Building 1F | après la fin | graphe : point 22, passage fermé avant |  | mr19i01, mr19i04 |
| mr19i03 | Dormitory GF | 1 | graphe : point 22 |  | mr07b03, mr19b01, mr19i05 |
| mr19i04 | Main Building 2F | après la fin | graphe : point 22, passage fermé avant |  | mr19i02 |
| mr19i05 | Dormitory 1F | 1 | graphe : point 22 |  | mr19i03 |
| mr19i06 | Sweet Shop | 4 | porte à clé |  | mr19b03 |
| mr19i07 | Storage Room | 2 | région |  | mr19i08 |
| mr19i08 | Club Room | 1 | graphe : point 22 |  | mr19b01, mr19i07 (clé 77) |
| mr20b01 | Tokyo International Airport | 1 | graphe : point 192 |  | mr20i01 |
| mr20b02 | Hobbes’s Hut | 3 | cité |  | mr20i02 |
| mr20b03 | Hobbes’s Hut | 3 | graphe : point 190 |  | mr20b06, mr20i02 |
| mr20b04 | FF Stadium Entrance | 2 | graphe : point 191 |  | mr20i03 |
| mr20b05 | Football Federation Building | 2 | graphe : point 193 |  | mr20i05 |
| mr20b06 | Near Hobbes’s Hut | 3 | graphe : point 190 |  | mr20b03 |
| mr20i01 | Tokyo International Airport | 1 | graphe : point 192 |  | mr20b01 |
| mr20i02 | Hobbes’s Hut Interior | 3 | graphe : point 190 |  | mr20b03 |
| mr20i03 | FF Stadium Hall | 2 | graphe : point 191 |  | mr20b04, mr20i04 |
| mr20i04 | FF Stadium | 2 | graphe : point 191 |  | mr20i03 |
| mr20i05 | Football Federation Lobby | 2 | graphe : point 193 |  | mr20b05, mr20i06 |
| mr20i06 | Football Federation Archives | 2 | graphe : point 193 |  | mr20i05 |
| mr20i07 | FFI Hall | 2 | cité |  | mr20b05, mr20i06 |
| mr21b01 | Liocott Airport | 5 | graphe : point 484 |  | mr21i06 |
| mr21b02 | Titanic Stadium | 5 | graphe : point 488 |  | mr21i01 |
| mr21b03 | Port Liocott | 5 | graphe : point 485 |  |  |
| mr21b04 | Central Park | 5 | graphe : point 486 |  | mr21i10 |
| mr21b05 | Liocott Hospital | 7 | graphe : point 487 |  | mr21i04 |
| mr21i01 | Titanic Stadium Hall | 5 | graphe : point 488 |  | mr21b02, mr21i02, mr21i03, mr21i07, mr21i08 |
| mr21i02 | T Stadium Locker Room | 5 | graphe : point 488 |  | mr21i01 |
| mr21i03 | Titanic Stadium | 5 | graphe : point 488 |  | mr21i01 |
| mr21i04 | Liocott Hospital | 7 | graphe : point 487 |  | mr21b05, mr21i05 |
| mr21i05 | Liocott Hospital | 7 | graphe : point 487 |  | mr21i04 |
| mr21i06 | Liocott Airport | 5 | graphe : point 484 |  | mr21b01 |
| mr21i07 | T Stadium Locker Room | 5 | graphe : point 488 |  | mr21i01 |
| mr21i08 | T Stadium Locker Room | 5 | graphe : point 488 |  | mr21i01 |
| mr21i10 | New Training Facility | 5 | graphe : point 486 |  | mr21b04 |
| mr22b01 | Shopping Area | 5 | graphe : point 233 |  | mr22b02, mr22i01, mr22i02, mr22i05 |
| mr22b02 | Dormitory | 5 | graphe : point 233 |  | mr22b01 |
| mr22i01 | Magic Moves & Kool Kit | 5 | graphe : point 233 |  | mr22b01 |
| mr22i02 | G-Mart | 5 | graphe : point 233 |  | mr22b01 |
| mr22i03 | Dormitory GF | 5 | cité |  | mr22b02, mr22i04 |
| mr22i04 | Dormitory 1F | 6 | cité |  | mr22i03 |
| mr22i05 | Training Facility Reception | 5 | graphe : point 233 |  | mr22b01 |
| mr23b01 | Fountain Street | 5 | graphe : point 253 |  | mr23b02, mr23i01 |
| mr23b02 | Empty Plot | 5 | graphe : point 253 |  | mr23b01, mr23i02 |
| mr23i01 | Magic Moves & Kool Kit | 5 | graphe : point 253 |  | mr23b01 |
| mr23i02 | G-Mart | 5 | graphe : point 253 |  | mr23b02 |
| mr24b01 | Main Street | 8 | graphe : point 274 |  | mr24b02, mr24i02, mr24i03 |
| mr24b02 | Park | 8 | graphe : point 274 |  | mr24b01, mr24i01 |
| mr24b04 | Football Pitch | 8 | graphe : point 276 |  |  |
| mr24i01 | Magic Moves | 8 | graphe : point 274 |  | mr24b02 |
| mr24i02 | Kool Kit | 8 | graphe : point 274 |  | mr24b01 |
| mr24i03 | G-Mart | 8 | graphe : point 274 |  | mr24b01 |
| mr25b01 | Main Street | 6 | graphe : point 295 |  | mr25b02, mr25b03, mr25i01, mr25i03 |
| mr25b02 | Statue Square | 6 | graphe : point 295 |  | mr25b01 |
| mr25b03 | Y-Junction | 6 | graphe : point 295 |  | mr25b01, mr25i02 |
| mr25i01 | Magic Moves | 6 | graphe : point 295 |  | mr25b01 |
| mr25i02 | Kool Kit | 6 | graphe : point 295 |  | mr25b03 |
| mr25i03 | G-Mart | 6 | graphe : point 295 |  | mr25b01 |
| mr26b01 | Entrance | 7 | graphe : point 316 |  | mr26b02, mr26b03, mr26i03 |
| mr26b02 | Station | 7 | graphe : point 316 |  | mr26b01, mr26i01 |
| mr26b03 | Scrapyard | 7 | graphe : point 316 |  | mr26b01, mr26i02 |
| mr26i01 | Magic Moves | 7 | graphe : point 316 |  | mr26b02 |
| mr26i02 | Kool Kit | 7 | graphe : point 316 |  | mr26b03 |
| mr26i03 | G-Mart | 7 | graphe : point 316 |  | mr26b01 |
| mr27b01 | Main Street | 9 | graphe : point 337 |  | mr27b02, mr27b03, mr27i03, mr88b01 |
| mr27b02 | Back Alley | 9 | graphe : point 337 |  | mr27b01, mr27i02 |
| mr27b03 | Side Street | 9 | graphe : point 337 |  | mr27b01, mr27i01 |
| mr27i01 | Magic Moves | 9 | graphe : point 337 |  | mr27b03 |
| mr27i02 | Kool Kit | 9 | graphe : point 337 |  | mr27b02 |
| mr27i03 | G-Mart | 9 | graphe : point 337 |  | mr27b01 |
| mr28b01 | Entrance | 10 | graphe : point 358 |  | mr28b02, mr28i02 |
| mr28b02 | Gathering Place | 10 | graphe : point 358 |  | mr28b01, mr28i01 |
| mr28i01 | Kool Kit | 10 | graphe : point 358 |  | mr28b02 |
| mr28i02 | G-Mart | 10 | graphe : point 358 |  | mr28b01 |
| mr29b04 | Hydra Stadium Entrance | 5 | graphe : point 379 |  | mr29b15, mr29i01 |
| mr29b05 | Port Hydra | 5 | graphe : point 379 |  | mr29b11 |
| mr29b11 | Route to Stadium | 5 | graphe : point 379 |  | mr29b05, mr29b12 |
| mr29b12 | Route to Stadium | 5 | graphe : point 379 |  | mr29b11, mr29b13 |
| mr29b13 | Route to Stadium | 5 | graphe : point 379 |  | mr29b12, mr29b14, mr29b15 |
| mr29b14 | Route to Stadium | 5 | graphe : point 379 |  | mr29b13 |
| mr29b15 | Route to Stadium | 5 | graphe : point 379 |  | mr29b04, mr29b13 |
| mr29i01 | Hydra Stadium | 5 | graphe : point 379 |  | mr29b04 |
| mr30b05 | Wildcat Stadium Entrance | 6 | graphe : point 400 |  | mr30b16, mr30i01 |
| mr30b06 | Port Wildcat | 6 | graphe : point 400 |  | mr30b11 |
| mr30b11 | Route to Stadium | 6 | graphe : point 400 |  | mr30b06, mr30b12, mr30b13 |
| mr30b12 | Route to Stadium | 6 | graphe : point 400 |  | mr30b11, mr30b13 |
| mr30b13 | Route to Stadium | 6 | graphe : point 400 |  | mr30b11, mr30b12, mr30b14, mr30b15 |
| mr30b14 | Route to Stadium | 6 | graphe : point 400 |  | mr30b13 |
| mr30b15 | Route to Stadium | 6 | graphe : point 400 |  | mr30b13, mr30b16 |
| mr30b16 | Route to Stadium | 6 | graphe : point 400 |  | mr30b05, mr30b15 |
| mr30i01 | Wildcat Stadium | 6 | graphe : point 400 |  | mr30b05 |
| mr31b05 | Peacock Stadium Entrance | 7 | graphe : point 423 |  | mr31b16, mr31i01 |
| mr31b06 | Port Peacock | 7 | graphe : point 421 |  | mr31b11 |
| mr31b11 | Route to Stadium | 7 | graphe : point 421 |  | mr31b06, mr31b12 |
| mr31b12 | Route to Stadium | 7 | graphe : point 421 |  | mr31b11, mr31b13 |
| mr31b13 | Route to Stadium | 7 | graphe : point 421 |  | mr31b12, mr31b14 |
| mr31b14 | Route to Stadium | 7 | graphe : point 421 |  | mr31b13, mr31b15 |
| mr31b15 | Route to Stadium | 7 | graphe : point 421 |  | mr31b14, mr31b16 |
| mr31b16 | Route to Stadium | 7 | graphe : point 421 |  | mr31b15 |
| mr31i01 | Peacock Stadium | 7 | graphe : point 423 |  | mr31b05 |
| mr32b06 | Condor Stadium Entrance | 8 | graphe : point 442 |  | mr32b07, mr32b11 |
| mr32b07 | Port Condor | 8 | graphe : point 442 |  | mr32b06 |
| mr32b11 | Condor Tower GF | 8 | graphe : point 442 |  | mr32b06, mr32b12 |
| mr32b12 | Condor Tower 1F | 8 | graphe : point 442 |  | mr32b11, mr32b13 |
| mr32b13 | Condor Tower 2F | 8 | graphe : point 442 |  | mr32b12, mr32b14, mr32b15 |
| mr32b14 | Condor Tower 3F | 8 | graphe : point 442 |  | mr32b13, mr32b15 |
| mr32b15 | Condor Tower 4F | 8 | graphe : point 442 |  | mr32b13, mr32b14, mr32b16 |
| mr32b16 | Condor Tower 5F | 8 | graphe : point 442 |  | mr32b15, mr32b17 |
| mr32b17 | Condor Tower 6F | 8 | graphe : point 442 |  | mr32b16, mr32i01 |
| mr32i01 | Condor Stadium | 8 | graphe : point 442 |  | mr32b17 |
| mr33b07 | Turtle Stadium Entrance | 9 | graphe : point 465 |  | mr33i01 |
| mr33b08 | Port Turtle | 9 | graphe : point 463 |  | mr33b13 |
| mr33b11 | Route to Stadium | 9 | graphe : point 463 |  | mr33b12, mr33b15 |
| mr33b12 | Route to Stadium | 9 | graphe : point 463 |  | mr33b11, mr33b13, mr33b15 |
| mr33b13 | Route to Stadium | 9 | graphe : point 463 |  | mr33b08, mr33b12, mr33b14 |
| mr33b14 | Route to Stadium | 9 | graphe : point 463 |  | mr33b13, mr33b16 |
| mr33b15 | Route to Stadium | 9 | graphe : point 463 |  | mr33b11, mr33b12, mr33b16, mr33b17 |
| mr33b16 | Route to Stadium | 9 | graphe : point 463 |  | mr33b14, mr33b15 |
| mr33b17 | Route to Stadium | 9 | graphe : point 463 |  | mr33b15, mr33b18 |
| mr33b18 | Route to Stadium | 9 | graphe : point 463 |  | mr33b17, mr33b19 |
| mr33b19 | Route to Stadium | 9 | graphe : point 463 |  | mr33b18, mr33b20 |
| mr33b20 | Route to Stadium | 9 | graphe : point 463 |  | mr33b19 |
| mr33i01 | Turtle Stadium | 9 | graphe : point 465 |  | mr33b07 |
| mr34b01 | Mt Magnitude Entrance | après la fin | graphe : point 224 |  | mr34b11 |
| mr34b11 | Mt Magnitude | après la fin | graphe : point 224 |  | mr34b01, mr34b12 |
| mr34b12 | Mt Magnitude | après la fin | graphe : point 224 |  | mr34b11, mr34b13 |
| mr34b13 | Mt Magnitude | après la fin | graphe : point 224 |  | mr34b12, mr34b14, mr34b15 |
| mr34b14 | Mt Magnitude | après la fin | graphe : point 224 |  | mr34b13 |
| mr34b15 | Mt Magnitude | après la fin | graphe : point 224 |  | mr34b13, mr34b16 |
| mr34b16 | Mt Magnitude | après la fin | graphe : point 224 |  | mr34b15, mr34b17, mr34b19 |
| mr34b17 | Mt Magnitude | après la fin | graphe : point 224 |  | mr34b16, mr34b18 |
| mr34b18 | Mt Magnitude | après la fin | graphe : point 224 |  | mr34b17, mr88i11 |
| mr34b19 | Mt Magnitude | après la fin | graphe : point 224 |  | mr34b16, mr34b20 |
| mr34b20 | Mt Magnitude | après la fin | graphe : point 224 |  | mr34b19, mr88i10 |
| mr34b21 | Mt Magnitude | après la fin | voisin |  | mr34b15, mr34i01 |
| mr34i01 | Legendary Land | après la fin | cité |  | mr34b21 |
| mr35b01 | Ogre Stadium Entrance | après la fin | cité |  | mr35b12, mr35i02 |
| mr35b11 | Underground Passage | après la fin | voisin |  | mr35b12, mr88b40 |
| mr35b12 | Sewer | après la fin | voisin |  | mr35b01, mr35b11 |
| mr35i01 |  | ? | inconnu |  | mr35b01 |
| mr88b01 | Zoolan’s Mansion | 9 | graphe : point 337 |  | mr27b01, mr88i01 |
| mr88b02 | ??? | 1 | cité |  | mr88b03 |
| mr88b03 | ??? | 10 | cité |  | mr88b02 |
| mr88b40 | Future - Residential Area | après la fin | voisin |  | mr35b11, mr88b41 |
| mr88b41 | Future - Street | 1 | vu en jeu |  | mr88b40, mr88b42 |
| mr88b42 | Future - Laboratory | après la fin | voisin |  | mr88b41 |
| mr88b51 | New River Bank | prologue | cité |  |  |
| mr88i01 | Mansion Hallway | 9 | graphe : point 337 |  | mr88b01, mr88i08, mr88i09 |
| mr88i02 | Mansion Side Room | 9 | graphe : point 337 |  | mr88i09 |
| mr88i08 | Mansion Hallway | 9 | graphe : point 337 |  | mr88i01 |
| mr88i09 | Mansion Hallway | 9 | graphe : point 337 |  | mr88i01, mr88i02 |
| mr88i10 | Celestial Garden | après la fin | graphe : point 224 |  | mr34b20 |
| mr88i11 | Demonic Gate | après la fin | graphe : point 224 |  | mr34b18 |
| mr88i21 | Training Facility | 1 | cité |  | mr21b04 |
| mr88i22 | Revolutionaries’ Forum | 4 | cité |  | mr21b04 |
| mr88i23 | Prof. Killard’s Lab | après la fin | cité |  | mr88b42 |
| mr88i24 | Canon’s House | ? | inconnu |  | mr88b40 |
| mr88i99 | Italy - Hospital | 8 | cité |  |  |
| mr99i03 | Inazuma Bus | 4 | cité | eve36131626 | mr00b01 |

## Boutiques

Source : `ShopName.dat`, `shop.dat`. 55 listes non vides.

| N° | Anglais | Français | Objets vendus |
|---|---|---|---|
| 1 | G-Mart - Inazuma | Goal-Marché - Inazuma | Milk, Mineral water, Rice ball, Cookie bar |
| 2 | Kool Kit - Inazuma | Étoffe des héros - Inazuma | Otaku boots, Chequered boots, Fresh boots, Umbrella boots, Practice gloves, Otaku gloves, Umbrella gloves, Dirty bracelet, Health bracelet |
| 3 | Kool Kit - Inazuma | Étoffe des héros - Inazuma | Fresh boots, Practice gloves, Doom Spear, Double Jaw, Electrap, Maximum Fire, Shadow Ray, Heaven’s Ascent, Samba Strike, Devil Ball, Doom Break, The Dawn, Club room key, Sweet shop key, Ticket of Darkness, Allstars Ticket, Brave Shot, Celestial Smash, Giant Spider, The Earth, Gungnir, Procyon Net, Stone Wall |
| 4 | Merchant - FF Stadium | Vendeur - Entrée du stade FF | Neo Galaxy, Drill Smasher, Triple Dash, Gemini kit, Epsilon kit, Genesis kit, Chaos kit, Fallen Zeus Ticket, Genesis Ticket, Death Zone 2, Almighty Cannon, Milk, Mineral water, Rice ball, Cookie bar, Otaku boots, Chequered boots, Thermo boots, Fresh boots, Umbrella boots, Hypno boots, Otaku gloves, Youth gloves, Hypno gloves, Micro gloves, Health bracelet, Friendship bracelet, Dirty bracelet, Youth bracelet, Gyro Head, Comet Shot |
| 5 | Merchant - Hobbes’s Hut | Vendeur - Chez Hobbes | Heel Kick, Bubble Gum, Double Touch, Poison Fog, Magic, Photon Crash, Horn Train, Supreme Spin, Fireball Head, Warp Space, Swan Dive, Milk, Mineral water, Sports drink, Rice ball, Cookie bar, Stamina bar, Chequered boots, Sally’s boots, Umbrella boots, Hypno boots, Air gloves, Hypno gloves, Steel gloves, Dirty bracelet, Youth bracelet, Health bracelet, Friendship bracelet |
| 6 | Merchant - Raimon Gym | Vendeur - Gymnase Raimon | Acrobat Bomber, Leaping Thunder, Rainbow Arc, Double Grenade, Megaton Head, Illusion Ball, Heat Tackle, Earthquake, Fake Bomber, Full Power Shield, Flower Power, Milk, Mineral water, Sports drink, Rice ball, Cookie bar, Stamina bar, Sally’s boots, Snow boots, Hypno boots, White boots, Sally’s gloves, Passion gloves, Pretty gloves 2, Maiden gloves |
| 7 | Magic Moves - Japanese Camp | Footech | Youth bracelet, Titanium bracelet, Friendship bracelet, Stylish bracelet, Spectacle Crash, Security Shot, Ribbon Shower, Afterimage, Kangaroo Kick, Gravitation, Flame Dance, Flame Breath, Black Hole, Utter Gutsiness Catch, Claw Slash, Dragon Cannon, Utter Gutsiness Club, Double Wrath Shot, Assault Shot, Meteor Shower, Warp Drive, Heavy Mettle, Perimeter Zone, Tsunami Wall, Wormhole, Table-Turner |
| 8 | G-Mart - Japanese Camp | Goal-Marché | Milk, Mineral water, Sports drink, Rice ball, Cookie bar, Stamina bar, Noodles |
| 9 | Kool Kit - Japanese Camp | Étoffe des héros | Security boots, Graft boots, Discipline boots, Youth boots, White boots |
| 10 | Magic Moves - English Camp | Footech | Breeze boots, Youth gloves, Victory gloves, Steel gloves, Surefire win gloves, Titanium bracelet, Passion bracelet, Friendship bracelet, Stylish bracelet, Clone Shot, Dragon Tornado |
| 11 | G-Mart - English Camp | Goal-Marché | Eternal Blizzard, Aurora Dribble, Abaddon Drop, The Tower, Clone Defence, Heavy Mettle, Volcano Cut, Wormhole, Sleeping Dust, Aurora Curtain |
| 12 | Kool Kit - English Camp | Étoffe des héros | Milk, Mineral water, Sports drink, Rice ball, Cookie bar, Stamina bar, Noodles |
| 13 | Magic Moves - Argentinian Camp | Footech | Graft boots, Arrow boots, Youth boots, White boots, Martial boots, Feather boots, Youth gloves, Fresh gloves, Passion gloves, Pretty gloves 2, Titanium bracelet, Passion bracelet, Victory bracelet, Stylish bracelet, Muscle bracelet |
| 14 | G-Mart - Argentinian Camp | Goal-Marché | Butterfly Trance, Wyvern Crash, Dual Strike, Whirlwind Drop, Big Fan, Clone Faker, Gale Dash, Invisible Fake, Divine Stamp, Mega Quake, The Tower, Clone Defence, Safety First, Majin The Hand, Storm Rider |
| 15 | Kool Kit - Argentinian Camp | Étoffe des héros | Milk, Mineral water, Sports drink, Super water, Rice ball, Cookie bar, Stamina bar, Hyper bar, Noodles |
| 16 | Magic Moves - Italian Camp | Footech | Graft boots, Arrow boots, Smart boots, White boots, Breeze boots, Martial boots, Feather boots, Victory gloves, Fresh gloves, Passion gloves, Steel gloves, Nature gloves, Passion bracelet, Flame bracelet, Stylish bracelet, Muscle bracelet |
| 17 | G-Mart - Italian Camp | Goal-Marché | Wyvern Blizzard, Death Zone, Eagle Buster, Double Tornado, Aikido, Rolling Hell, Armadillo Circus, Dash Storm, Road Roller, Whirlwind Force, Asteroid Belt, Fist of Justice, Dual Smash, Clone Block, Double Rocket |
| 18 | Kool Kit - Italian Camp | Étoffe des héros | Milk, Mineral water, Sports drink, Super water, Rice ball, Cookie bar, Stamina bar, Hyper bar, Noodles, Fine veggies |
| 19 | Magic Moves - American Camp | Footech | Smart boots, Bullet boots, Prestige boots, Feather boots, Winged boots, Falcon shoes, Steel gloves, Surefire win gloves, Nature gloves, Prestige gloves |
| 20 | G-Mart - American Camp | Goal-Marché | Destruction gloves, Peach bracelet, Victory bracelet, Muscle bracelet, Wish bracelet, The Phoenix, Revolution V, Cosmic Blast, Armadillo Circus, Dash Storm, Mole Shuffle, Clone Faker |
| 21 | Kool Kit - American Camp | Étoffe des héros | Shooting Star, Circus Block, Dual Storm, Double Cyclone, Clone Block, Double Rocket, Counter Strike, Storm Rider, Milk, Mineral water, Sports drink, Super water |
| 22 | Magic Moves - Brazilian Camp | Footech | Rice ball, Cookie bar, Stamina bar, Hyper bar, Noodles, Map of Fukuoka, Zeus Ticket, Arrow boots |
| 23 | G-Mart - Brazilian Camp | Goal-marché | Smart boots, Bullet boots, Breeze boots, Feather boots, Winged boots, Passion gloves, Steel gloves, Surefire win gloves, Nature gloves, Flame bracelet, Peach bracelet, Muscle bracelet, Wish bracelet |
| 24 | Kool Kit - Brazilian Camp | Étoffe des héros | Legendary Wolf, Twin Boost F, Heaven’s Time, Breakthrough 2, Aikido, Rolling Hell, No Escape, Whale Guard, Planet Shield, Gigant Wall, Triple Defence, Fist of Justice, Dual Smash |
| 25 | Magic Moves - Victoirean Camp | Footech | Milk, Mineral water, Sports drink, Super water, Special drink, Rice ball, Cookie bar, Stamina bar, Hyper bar, Special bar, Noodles, Fine veggies |
| 26 | G-Mart - Victoirean Camp | Goal-Marché | Bullet boots, Prestige boots, Wrath boots, Winged boots, Falcon shoes, Bikers boots, Surefire win gloves, Nature gloves, Destruction gloves, Resort gloves, Victory bracelet, Land bracelet, Fervour bracelet, Wish bracelet, Lucky bracelet |
| 27 | Kool Kit - Victoirean Camp | Étoffe des héros | Triple Boost, Emperor Penguin No. 1, Tri-Pegasus, Triangle Z, Inazuma Break, Dual Pass, Three-Legged Rush, Heaven’s Time, Breakthrough 2, Hurricane Arrows, Body Shield, Harvest, Beast Fang |
| 28 | G-Mart - Station | Goal-Marché - Gare | Milk, Mineral water, Sports drink, Super water, Special drink, Rice ball, Cookie bar, Stamina bar, Hyper bar, Special bar, Noodles, Fine veggies |
| 29 | Magic Moves - Hokkaido | Footech - Hokkaïdo | Prestige boots, Wrath boots, Scorched boots, Falcon shoes, Bikers boots, Frozen boots, Nature gloves, Prestige gloves, Resort gloves, Big Bang gloves, Land bracelet, Fervour bracelet, Inazuma bracelet, Wish bracelet, Lucky bracelet |
| 30 | G-Mart - Hokkaido | Goal-Marché - Hokkaïdo | Exotic bracelet, Milk, Mineral water, Sports drink, Rice ball, Cookie bar, Stamina bar |
| 31 | Kool Kit - Hokkaido | Étoffe des héros - Hokkaïdo | Freeze Shot, Wrath Shot, Meteor Attack, Condor Dive, Dirt Ball, Moonsault, Attack Scan, Super Armadillo, Whirlwind Twister |
| 32 | Magic Moves - Osaka | Footech - Osaka | Fake Ball, Land Of Ice, Super Sumo Stomp, Blade Attack, Aurora Curtain, Rocket Kobushi, Power Shield, Wild Claw, Eternal Blizzard, Aurora Dribble, Milk, Mineral water, Sports drink, Rice ball, Cookie bar |
| 33 | G-Mart - Osaka | Goal-Marché - Osaka | Chequered boots, Thermo boots, Snow boots |
| 34 | Kool Kit - Osaka | Étoffe des héros - Osaka | Fresh boots, Youth boots, Air gloves, Northern gloves, Health bracelet, Friendship bracelet, Dirty bracelet, Youth bracelet |
| 35 | Magic Moves - Nara | Footech - Nara | Steeple Shot, Dynamite Shot, Kung Fu Header, Back Tornado, Fire Tornado, Patriot Shot, Cross Drive, Run Ball Run, Zigzag Spark, Bewildered, Ribbon Shower, Spider Web, Spinning Cut, Sliding Goal, Shot Pocket, God Hand, Flower Power |
| 36 | G-Mart - Nara | Goal-Marché - Nara | Milk, Mineral water, Sports drink, Rice ball, Cookie bar, Stamina bar, Map of Naniwa Land |
| 37 | Kool Kit - Nara | Étoffe des héros - Nara | Thermo boots, Security boots, Fresh boots, Youth boots, Air gloves, Youth gloves, Victory gloves, Micro gloves, Pretty gloves 2, Youth bracelet, Titanium bracelet, Health bracelet, Friendship bracelet, Stylish bracelet |
| 38 | Magic Moves - Okinawa | Footech - Okinawa | Inazuma Drop, Twin Boost, Hawk Shot, Utter Gutsiness Bat, Shine Drive, Dark Tornado, Kung Fu Fighting, Deceptor Dribble, Whirlwind Cut, Breakthrough, Mole Fake, Cyclone, Shadow Stitch, Heat Tackle, Blazing Knuckle, Whirlwind |
| 39 | G-Mart - Okinawa | Goal-Marché - Okinawa | Milk, Mineral water, Sports drink, Rice ball, Cookie bar, Stamina bar, Noodles |
| 40 | Kool Kit - Okinawa | Étoffe des héros - Okinawa | Security boots, Thermo boots, Graft boots, Arrow boots, Youth boots, White boots, Stardust boots, Breeze boots, Passion gloves, Steel gloves, Strong man gloves, Youth bracelet, Titanium bracelet, Passion bracelet, Friendship bracelet, Stylish bracelet |
| 41 | G-Mart - Kyoto | Goal-Marché - Kyoto | Ganymede Ray, Reflect Buster, Inazuma-1, Tsunami Boost, Astro Break, Prima Donna, Dark Whirlwind, Breakthrough, Mole Fake, Perimeter Zone, Sleeping Dust, Cyclone, Shadow Stitch, Safety First |
| 42 | Kool Kit - Kyoto | Étoffe des héros - Kyoto | Flame Breath, Shot Pocket, Table-Turner, Milk, Mineral water, Sports drink, Rice ball, Cookie bar, Stamina bar, Noodles |
| 43 | Magic Moves - Fukuoka | Footech - Fukuoka | Graft boots, Arrow boots, Discipline boots, Youth boots, White boots, Stardust boots, Breeze boots, Ninja boots |
| 44 | Kool Kit - Fukuoka | Étoffe des héros - Fukuoka | Victory gloves, Passion gloves, Steel gloves, Strong man gloves, Passion bracelet, Flame bracelet, Stylish bracelet, Muscle bracelet, Milk, Mineral water, Sports drink, Rice ball, Cookie bar |
| 45 | Magic Moves - Ehime | Footech - Ehime | Stamina bar, Noodles, Graft boots, Discipline boots |
| 46 | G-Mart - Ehime | Goal-Marché - Ehime | Smart boots, Naniwa boots, White boots, Breeze boots, Victory boots, Victory gloves, Passion gloves, Kung fu gloves, Dirty bracelet, Titanium bracelet, Flame bracelet, Health bracelet, Friendship bracelet, Muscle bracelet |
| 47 | Super Shop | Super Shop | Divine Arrows, Fire Rooster, Emperor Penguin No. 2, Land Dragon, Butterfly Trance, Dual Strike, Lightning Sprint, Three-Legged Rush, Big Fan, Invisible Fake, Mega Wall, Whirlwind Force, Shooting Star, Triple Defence, Counter Strike |
| 48 | Sweet Shop | Confiserie | Arrow boots, Smart boots, Bullet boots, Twilight boots, Breeze boots, Ninja boots, Victory boots, Passion gloves, Steel gloves, Strong man gloves, Sunset gloves, Flame bracelet, Peach bracelet, Land bracelet, Muscle bracelet, Wish bracelet, Lucky bracelet |
| 49 | G-Mart Representative | Représentant Goal-Marché | Land Dragon, Wyvern Crash, Revolution V, Whirlwind Drop, Dragon Tornado, Utter Gutsiness Club, Lightning Sprint, Mole Shuffle, Gale Dash, Circus Block, Dual Storm, Double Cyclone, Mega Quake, Majin The Hand, Tsunami Wall |
| 50 | Super Shop Redux | Néo Super Shop | Milk, Mineral water, Sports drink, Super water, Rice ball, Cookie bar, Stamina bar, Hyper bar, Noodles |
| 51 | 0 | 0 | The Galaxy, Inazuma-1 Drop, Gaia Break, Dark Phoenix, Boost Glider, Bamboo Pattern, Perfect Tower, Triple God Hand, Infinite Wall, Temporal Wall, Maize boots, Shadow boots, Betrayal gloves, Forest gloves, Cosmos bracelet |
| 52 | 0 | 0 | Hellfire, Astro Gate, Gladius Arch, Bewilder Blast, Southern Cross, Gravestone, Barrier Reef, Study, Slack Off |
| 53 | 0 | 0 | Milk, Mineral water, Sports drink, Rice ball, Cookie bar, Stamina bar, Noodles |
| 54 | 0 | 0 | God Break, Gaia Break, Boost Glider, Breakthrough 3, Perfect Tower, Triple God Hand, Infinite Wall, Temporal Wall, Shadow boots, Legendary boots |
| 55 | 0 | 0 | Maize boots, Inazuma boots, Cosmos bracelet, Strongest bracelet |

## Techniques

Source : `command.dat` / `command.STR`. 405 fiches nommées.

| N° | Anglais | Français |
|---|---|---|
| 1 | Feint | Feinte |
| 2 | Charge | Dribble |
| 3 | Dodge | Esquive |
| 10 | Tackle | Contact |
| 11 | Sliding tackle | Tacle |
| 12 | Block | Blocage |
| 20 | Shoot | Tir |
| 21 | Chip shot | Lob |
| 22 | Volley | Volée |
| 23 | Header | Tête |
| 30 | Catch | Arrêt |
| 31 | Punch | Coup de poing |
| 51 | Keeper Plus | Gardien + |
| 52 | Speed Plus | Vitesse + |
| 53 | Shoot Plus | Tir + |
| 54 | Defence Plus | Défense + |
| 55 | Offence Plus | Attaque + |
| 56 | Recovery | Rétablissement |
| 57 | Trickery! | Simulation |
| 58 | Charm Up! | Séductrice |
| 59 | Cool Up! | Séducteur |
| 60 | Economy! | Économies |
| 61 | Big Moves! | Super techniques |
| 62 | Power Element | Super éléments |
| 63 | Study | Travailleur |
| 64 | Slack Off | Fainéant |
| 65 | Critical! | Critique |
| 66 | No Element | Sans élément |
| 67 | Lucky! | Super chance |
| 68 | Jinx | Super poisse |
| 69 | Speed Force | Vitesse pour tous |
| 70 | Shot Force | Tir pour tous |
| 71 | Defence Force | Défense pour tous |
| 72 | Offence Force | Attaque pour tous |
| 73 | Never Give Up | Rage de vaincre |
| 74 | Move It! | En avant ! |
| 75 | Everyone Move It! | Tous en avant ! |
| 76 | Comeback Kid! | Second souffle |
| 77 | Put Your Back Into It! | Donne-toi à fond ! |
| 78 | Like the wind! | Léger comme l’air |
| 79 | Up a tree! | Dur comme du bois |
| 80 | On fire! | Tout feu, tout flamme |
| 81 | Down to earth! | Les pieds sur terre |
| 101 | Clone Faker | Détriplement |
| 102 | Flurry Dash | Dribble rafale |
| 103 | Whirlwind Twister | Tourbillon |
| 104 | Illusion Ball | Ballon illusoire |
| 105 | Dash Accelerator | Accélération |
| 106 | Rolling Hell | Roue combinée |
| 107 | Heat Tackle | Charge enflammée |
| 108 | Zigzag Spark | Électrocution |
| 109 | Rodeo Clown | Clown acrobate |
| 110 | Black Magic | Malédiction |
| 111 | Super Armadillo | Tatou géant |
| 112 | Poison Fog | Nuage de poison |
| 113 | Attack Scan | Scanner attaque |
| 114 | Bewildered | Confusion |
| 115 | Boost Glider | Tête chercheuse |
| 116 | Afterimage | Holo-dribble |
| 117 | Mole Fake | Feinte de la taupe |
| 118 | Whirlwind Cut | Esprit du vent |
| 119 | Monkey Turn | Pirouette du singe |
| 120 | The Wall | Le mur |
| 121 | Diabolical Cut | Barrière endiablée |
| 122 | Killer Slide | Tacle de la mort |
| 123 | Coil Turn | Spirale de défense |
| 124 | Earthquake | Séisme |
| 125 | Quick Draw | Subtilisation |
| 126 | Spider Web | Toile d’araignée |
| 127 | Cyclone | Cyclone |
| 128 | Fake Ball | Balle factice |
| 129 | Shadow Stitch | Ombre furtive |
| 130 | Sumo Stomp | Sumo-secousse |
| 131 | Horn Train | Taureau furieux |
| 132 | Hurricane Arrows | Flèche ouragan |
| 133 | Spinning Cut | Scie circulaire |
| 134 | Defence Scan | Scanner défense |
| 135 | Ghost Pull | Spectre vengeur |
| 136 | Doppelganger | Sosie |
| 137 | Bamboo Pattern | Danse du bambou |
| 138 | Harvest | Fauchage |
| 139 | Divine Stamp | Pied céleste |
| 140 | Inazuma Drop | Trampoline du tonnerre |
| 141 | Dragon Crash | Choc du dragon |
| 142 | Twin Boost | Tir puissance 2 |
| 143 | Fire Tornado | Tornade de feu |
| 144 | Wrath Shot | Tir fatal |
| 145 | Inazuma-1 | Foudre |
| 146 | Grenade Shot | Tir grenade |
| 147 | Death Zone | Triangle de la mort |
| 148 | Phantom Shot | Tir fantôme |
| 149 | Hawk Shot | Tir du faucon |
| 150 | Meteor Attack | Tir météore |
| 151 | Snake Shot | Souffle du serpent |
| 152 | Spinning Shot | Tir hélicoptère |
| 153 | Comet Shot | Tir comète |
| 154 | Rolling Kick | Frappe rotative |
| 155 | Clone Shot | Tir puissance 3 |
| 156 | Dynamite Shot | Tir dynamite |
| 157 | Patriot Shot | Tir de barrage |
| 158 | Spiral Shot | Tir en spirale |
| 159 | Freeze Shot | Tir glacial |
| 160 | Tiger Drive | Frappe du tigre |
| 161 | Tornado Catch | Arrêt tourbillon |
| 162 | God Hand | Main céleste |
| 163 | Power Shield | Bouclier d’énergie |
| 164 | Fireball Knuckle | Poing ardent |
| 165 | Shot Pocket | Protecto-bulle |
| 166 | Warp Space | Distorsion |
| 167 | Counter Strike | Contre-attaque |
| 168 | Sliding Goal | Cible mouvante |
| 169 | Triple Defence | Triple défense |
| 170 | Pressure Punch | Sentinelle |
| 171 | Toughness Block | Blocage de force |
| 172 | Full Power Shield | Bouclier d’énergie totale |
| 173 | Wood Chopper | Hache du bûcheron |
| 174 | Whirlwind | Tornades |
| 175 | Rocket Kobushi | Blocage fusée |
| 176 | Wild Claw | Griffes bestiales |
| 177 | Gigant Wall | Muraille géante |
| 178 | Mistral | Bourrasque |
| 179 | Killer Blade | Lame gardienne |
| 180 | Tsunami Wall | Muraille tsunami |
| 181 | Blazing Knuckle | Poing explosif |
| 182 | Majin The Hand | Main magique |
| 183 | Infinite Wall | Muraille infinie |
| 184 | Snow Angel | Ange des neiges |
| 185 | Barbarian Shield | Muraille barbare |
| 186 | Majin The Hand | Main magique |
| 187 | God Hand | Main céleste |
| 188 | Ground Quake | Choc sismique |
| 189 | Desert Blast | Tempête du désert |
| 190 | Cross Drive | Shoot en croix |
| 191 | Teleport Shot | Portique mystère |
| 192 | Psycho Shot | Tir psychique |
| 193 | Condor Dive | Attaque du condor |
| 194 | Run Ball Run | Super rotation |
| 195 | Triangle Z | Triangle Z |
| 196 | Utter Gutsiness Bat | Batte toute-puissante |
| 197 | Reflect Buster | Tir ricochets |
| 198 | Kung Fu Header | Tête kung-fu |
| 199 | Shine Drive | Tir aveuglant |
| 200 | Divine Arrows | Flèche céleste |
| 201 | Back Tornado | Tornade inversée |
| 202 | Tarzan Kick | Saut de Tarzan |
| 203 | God Knows | Savoir suprême |
| 204 | Dragon Tornado | Tornade du dragon |
| 205 | Dirt Ball | Balle de terre |
| 206 | Fire Rooster | Oiseau de feu |
| 207 | Inazuma Break | Éclair pulvérisant |
| 208 | The Galaxy | Tir galactique |
| 209 | Emperor Penguin No. 2 | Manchot empereur n° 2 |
| 210 | Heaven’s Time | Instant céleste |
| 211 | Breakthrough | Passage en force |
| 212 | Dash Storm | Attaque tempête |
| 213 | Moonsault | Salto lunaire |
| 214 | Magic | Disparition |
| 215 | The Phoenix | Phénix |
| 216 | Baby Dragon | Tir du dragon noir |
| 217 | Dark Tornado | Tornade noire |
| 218 | Inazuma Drop | Trampoline du tonnerre |
| 219 | Inazuma Break | Éclair pulvérisant |
| 220 | Am-Bush | Embuscade |
| 221 | Gravestone | Pierre tombale |
| 222 | Racing Flame | Balayette enflammée |
| 223 | Iron Wall | Mur de fer |
| 224 | Power Charge | Charge de puissance |
| 225 | Vac Attack | Aspir-attaque |
| 226 | Yo-Yo Ball | Dribble yoyo |
| 227 | Rolling Slide | Tacle acrobate |
| 229 | Stone Prison | Prison de pierre |
| 230 | Mega Quake | Méga séisme |
| 231 | Blade Attack | Lame sismique |
| 232 | About Face | Contournement |
| 233 | Excalibur | Excalibur |
| 234 | Hellfire | Flammes infernales |
| 235 | The Typhoon | Le typhon |
| 236 | Whirlwind Drop | Tourbillon trampoline |
| 237 | Thunder Beast | Bête du tonnerre |
| 238 | Tiger Storm | Tempête du tigre |
| 239 | Dragon Slayer | Mégadragon |
| 240 | Gladius Arch | Cercle d’épées |
| 241 | Emperor Penguin No. 3 | Manchot empereur n° 3 |
| 242 | Grand Fenrir | Grand Fenrir |
| 243 | Odin Sword | Épée d’Odin |
| 244 | Heavenly Drive | Éclat divin |
| 245 | Samba Strike | Tir samba |
| 246 | The Dawn | Tir de la genèse |
| 247 | Big Bang | Big Bang |
| 248 | The Hurricane | Ouragan |
| 249 | Megalodon | Mégalodon |
| 250 | Paladin Strike | Attaque du paladin |
| 251 | Banana Shot | Tir banane |
| 252 | The Tube | Le rouleau |
| 253 | Gunshot | Boulet de canon |
| 254 | Fireball Screw | Tourbillon de feu |
| 255 | Mirage Shot | Tir mirage |
| 256 | Pegasus Shot | Tir pégase |
| 257 | Unicorn Boost | Tir de la licorne |
| 258 | Jet Stream | Ouragan Inazuma |
| 259 | Grand Fire | Feu tout-puissant |
| 260 | Brave Shot | Tir vaillant |
| 261 | Eternal Blizzard | Blizzard éternel |
| 262 | Fireball Storm | Tempête de feu |
| 263 | Tsunami Boost | Tir tsunami |
| 264 | Death Zone 2 | Triangle de la mort 2 |
| 265 | The Earth | La terre |
| 266 | Rainbow Arc | Tir arc-en-ciel |
| 267 | Astro Break | Tir astral |
| 268 | Acrobat Bomber | Artilleur acrobatique |
| 269 | Kung Fu Fighting | Attaque kung-fu |
| 270 | Double Grenade | Double grenade |
| 271 | Gyro Head | Tête giratoire |
| 272 | Revolution V | Révolution V |
| 273 | Heel Kick | Pied en marteau |
| 274 | Dragon Cannon | Canon du dragon |
| 275 | Dual Strike | Attaque en duo |
| 276 | Legendary Wolf | Loup légendaire |
| 277 | Emperor Penguin No. 1 | Manchot empereur n° 1 |
| 278 | Bed Of Roses | Tir de la rose |
| 279 | Utter Gutsiness Club | Club tout-puissant |
| 280 | Double Wrath Shot | Double tir fatal |
| 281 | Land Dragon | Éveil du dragon |
| 282 | Tri-Pegasus | Tri-Pégase |
| 283 | Inazuma-1 Drop | Super trampoline du tonnerre |
| 284 | Ganymede Ray | Rayon Ganymède |
| 285 | Leaping Thunder | Éclair bondissant |
| 286 | Eagle Buster | Attaque de l’aigle |
| 287 | Butterfly Trance | Danse des papillons |
| 288 | Cosmic Blast | Frappe cosmique |
| 289 | Gaia Break | Frappe de Gaïa |
| 290 | Spectacle Crash | Brise-lunettes |
| 291 | Twin Boost F | Tornade puissance 2 |
| 292 | Double Tornado | Tornade double |
| 293 | Security Shot | Tir de sécurité |
| 294 | Supernova | Supernova |
| 295 | Space Penguin | Manchot spatial |
| 296 | Wyvern Crash | Choc de la vouivre |
| 297 | Wyvern Blizzard | Blizzard de la vouivre |
| 298 | Cross Fire | Feu glacé |
| 299 | Dark Phoenix | Phénix noir |
| 300 | Triple Boost | Triple tir |
| 301 | Neo Galaxy | Nouvelle galaxie |
| 302 | Assault Shot | Frappe d’assaut |
| 303 | God Break | Tir solaire |
| 304 | Megaton Head | Tête explosive |
| 305 | Steeple Shot | Tour de la comète |
| 306 | Meteor Blade | Météore géant |
| 307 | Gungnir | Gungnir |
| 308 | Atomic Flare | Éruption solaire |
| 309 | Northern Impact | Impact nordique |
| 310 | Fire Blizzard | Blizzard enflammé |
| 311 | Cross Fire | Feu glacé |
| 312 | Fire Blizzard | Blizzard enflammé |
| 313 | Meteor Blade | Météore géant |
| 314 | Chaos Break | Tir chaotique |
| 315 | Astro Gate | Portail astral |
| 316 | Double Jaw | Mâchoires doubles |
| 317 | Eiffel Tower | Tir Eiffel |
| 318 | Slingshot | Lance-pierre |
| 319 | Sweet Deal | Carte-attaque |
| 320 | Emperor Penguin X | Manchot empereur X |
| 321 | Deceptor Dribble | Dribble spectral |
| 322 | Invisible Fake | Camouflage |
| 323 | Gale Dash | Course tempête |
| 324 | Three-Legged Rush | Trépied turbo |
| 325 | Aurora Dribble | Dribble boréal |
| 326 | Double Touch | Une-deux solitaire |
| 327 | Dual Pass | Passe en duo |
| 328 | Bubble Gum | Chewing-gum |
| 329 | Prima Donna | Prima donna |
| 330 | Armadillo Circus | Tatou de cirque |
| 331 | Breakthrough 2 | Passage en force 2 |
| 332 | Triple Dash | Course triple |
| 333 | Lightning Sprint | Sprint éclair |
| 334 | Aikido | Danse charmante |
| 335 | Mole Shuffle | Taupe factice |
| 336 | Dark Whirlwind | Tourbillon de poison |
| 337 | Warp Drive | Tunnel alternatif |
| 338 | Meteor Shower | Pluie de météores |
| 339 | Southern Cross | Croix du Sud |
| 340 | Ribbon Shower | Danse du ruban |
| 341 | Big Fan | Coup d’éventail |
| 342 | Flame Veil | Voile de feu |
| 343 | Water Veil | Voile d’eau |
| 344 | Field of Force | Champ d’énergie |
| 345 | Kangaroo Kick | Frappe kangourou |
| 346 | Abaddon Drop | Talon infernal |
| 347 | Bewilder Blast | Dribble explosif |
| 348 | The Ikaros | Icare |
| 350 | Wind God’s Dance | Danse d’Éole |
| 351 | Card Slap | Carte surprise |
| 352 | Matador Feint | Esquive du torero |
| 353 | Super Elastico | Super Elastico |
| 354 | Echo Ball | Dribble strident |
| 355 | Liar Shot | Tir menteur |
| 356 | Air Ride | Planche volante |
| 357 | Breakthrough 3 | Passage en force 3 |
| 358 | Dog Run | Ballon furtif |
| 359 | Sub-Terfuge | Sous-marin |
| 360 | Ultra Moon | Mégalune |
| 361 | Shooting Star | Étoile filante |
| 362 | Land Of Ice | Patinoire |
| 363 | Clone Defence | Tacle puissance 3 |
| 364 | Circus Block | Tacle périlleux |
| 365 | Heavy Mettle | Ballon de plomb |
| 366 | The Tower | La tour |
| 367 | Photon Crash | Flash photonique |
| 368 | Gravitation | Gravité |
| 369 | Dual Storm | Flammes en duo |
| 370 | Supreme Spin | Toupie géante |
| 371 | Fake Bomber | Feinte de la bombe |
| 372 | Volcano Cut | Volcan circulaire |
| 373 | Super Sumo Stomp | Sumo-écrasement |
| 374 | Planet Shield | Lancer de planète |
| 375 | Sigma Zone | Zone sigma |
| 376 | Double Cyclone | Double cyclone |
| 377 | No Escape | Sans issue |
| 378 | Flame Dance | Danse ardente |
| 379 | Asteroid Belt | Astéroïdes |
| 380 | Body Shield | File indienne |
| 381 | Perimeter Zone | Zone analytique |
| 382 | Mega Wall | Méga mur |
| 383 | Road Roller | Tacle compacteur |
| 384 | Sleeping Dust | Parfum enivrant |
| 385 | Ignite Steal | Tacle incendiaire |
| 386 | Whale Guard | Baleine furieuse |
| 387 | Whirlwind Force | Tourbillon vivant |
| 388 | Mad Express | Train fou |
| 389 | Frozen Steal | Tacle glacial |
| 390 | Stone Wall | Mur de roches |
| 391 | Perfect Tower | Tour parfaite |
| 392 | The Mountain | La montagne |
| 393 | Zigzag Flame | Zigzag de feu |
| 394 | Heaven’s Ascent | Montée céleste |
| 395 | Hell’s Descent | Chute infernale |
| 401 | Mugen The Hand | Mains de l’infini |
| 402 | Utter Gutsiness Catch | Arrêt tout-puissant |
| 403 | Fireball Head | Tête ardente |
| 404 | Aurora Curtain | Rideau boréal |
| 405 | Table-Turner | Excavation |
| 406 | Flame Breath | Cracheur de feu |
| 407 | Beast Fang | Morsure sauvage |
| 408 | Drill Smasher | Perceuse |
| 409 | Clone Block | Arrêt puissance 3 |
| 410 | Dimensional Hand | Main dimensionnelle |
| 411 | Claw Slash | Ongles acérés |
| 412 | Dual Smash | Double pression |
| 413 | Double Rocket | Double fusée |
| 414 | Flower Power | Trombe de pétales |
| 415 | Swan Dive | Saut de l’ange |
| 416 | Triple God Hand | Triple main céleste |
| 417 | Black Hole | Trou noir |
| 418 | Safety First | Arrêt de sécurité |
| 419 | Wormhole | Trou de ver |
| 420 | Temporal Wall | Mur temporel |
| 421 | Procyon Net | Filet stellaire |
| 422 | Fist of Justice | Poing de la justice |
| 423 | Burnout | Carbonisation |
| 424 | Ice Block | Bloc de glace |
| 425 | Hammer of Fury | Poing de la colère |
| 426 | Soul Hand | Main de l’âme |
| 427 | God Hand X | Main céleste X |
| 428 | Fiend Hand | Mains du colosse |
| 429 | God Catch | Arrêt céleste |
| 430 | Storm Rider | Tempête de sable |
| 431 | Flash Upper | Uppercut foudroyant |
| 432 | Nitro Slap | Paumes explosives |
| 433 | Barrier Reef | Grande barrière de corail |
| 434 | Giant Spider | Mégaraignée |
| 435 | Galatyn | Épée défensive |
| 436 | Colosseum Guard | Garde du Colisée |
| 437 | Million Hands | Mur de mains |
| 438 | Capoeira Grab | Arrêt capoeira |
| 439 | The Stinger | Coup d’estoc |
| 440 | Shot Trap | Piège laser |
| 441 | Card Protector | Barrière d’atouts |
| 442 | High Voltage | Haute tension |
| 443 | Omega Hand | Main Oméga |
| 444 | Electrap | Piège électrique |
| 445 | Celestial Zone | Zone sacrée |
| 446 | The End | La fin |
| 447 | Needle Hammer | Barrage électrique |
| 451 | Remote Combustion | Tir téléguidé |
| 452 | X Blast | Rayon X |
| 453 | Almighty Cannon | Canon céleste |
| 454 | Dark Matter | Matière noire |
| 455 | Shadow Ray | Rayon noir |
| 456 | Maximum Fire | Brasier absolu |
| 457 | Prime Legend | Légende suprême |
| 458 | Doom Rain | Pluie des ténèbres |
| 459 | Doom Spear | Lance des ténèbres |
| 460 | Doom Break | Choc des ténèbres |
| 461 | Shadow Ray | Rayon noir |
| 462 | Celestial Smash | Frappe stellaire |
| 463 | Clone Death Zone | Triangle de la mort puiss. 3 |
| 464 | Clone Penguin | Manchot puissance 3 |
| 471 | Angel Ball | Ballon angélique |
| 472 | Devil Ball | Ballon diabolique |
| 497 | パス | パス |
| 498 | クリア | クリア |
| 501 | 無人ゴールシュート | 無人ゴールシュート |
| 502 | ＰＫシュート | ＰＫシュート |
| 505 | ＰＫキャッチ | ＰＫキャッチ |
| 506 | ＰＫパンチング | ＰＫパンチング |

## Équipes

Source : `team.pkh` / `team.pkb`. 534 équipes nommées.

| N° | Anglais | Français |
|---|---|---|
| 1 | Inazuma National | Inazuma Japon |
| 2 | Royal Academy | Royal Academy |
| 3 | Occult | Occulte |
| 4 | Wild | Wild |
| 5 | Brainwashing | Cybertech |
| 6 | Otaku | Otaku |
| 7 | Shuriken | Shuriken |
| 8 | Farm | Terria |
| 9 | Kirkwood | Kirkwood |
| 10 | Zeus | Zeus |
| 11 | Inazuma Kids FC | Inazuma KFT |
| 12 | Umbrella | Umbrella |
| 13 | Street Sally’s | Street Sally’s |
| 14 | Raimon Veterans | Ancien Inazuma |
| 15 | Raimon | Raimon |
| 16 | FFI Trials Team A | Équipe de sél. A |
| 17 | FFI Trials Team B | Équipe de sél. B |
| 18 | Neo National | Néo Japon |
| 19 | Big Waves | Big Waves |
| 21 | Fire Dragon | Dragons de feu |
| 26 | All-Girls | Sél. belles gosses |
| 27 | Desert Lions | Lions du désert |
| 28 | Dark Angels | Anges noirs |
| 29 | Team Ogre | Ogres |
| 31 | Gemini Storm | Tempête des Gémeaux |
| 32 | Epsilon | Epsilon |
| 33 | The Genesis | Genesis |
| 34 | Advanced Epsilon | Epsilon + |
| 35 | Secret Service | Services secrets |
| 36 | Alpine | Alpin |
| 37 | Cloister Divinity | Cloître sacré |
| 38 | Royal Academy Rdx. | Nouvelle Royal Ac. |
| 39 | Fauxshore | Fauxshore |
| 40 | Mary Times | Mary Times |
| 41 | Dark Emperors | Empereurs noirs |
| 42 | Triple C | Triple C |
| 43 | Robot Guards | Robots de garde |
| 44 | Forest Team | Sous-bois FC |
| 45 | Young Inazuma | Jeunes Inazuma |
| 47 | Prominence | Prominence |
| 48 | Diamond Dust | Diamond Dust |
| 49 | Chaos | Chaos |
| 50 | Queen’s Knights | Knights of Queen |
| 51 | Team D | Équipe D |
| 52 | The Empire | Empereurs |
| 53 | Unicorn | Licornes |
| 54 | Orpheus | Orphée |
| 55 | The Kingdom | Kingdom |
| 56 | Team Zoolan | Zoolan Team |
| 57 | Little Gigantes | Petits géants |
| 58 | Rose Griffons | Roses griffons |
| 59 | Red Matador | Toreros rouges |
| 60 | Brocken Brigade | Brocken Bogue |
| 61 | The Cape Crusaders | Antilopes |
| 62 | Apostles from the Sky | Messagers du ciel |
| 63 | Devil Army Z | Armée des démons Z |
| 68 | Orpheus | Orphée |
| 69 | ??? | ??? |
| 70 | Runners | Coureurs tapageurs |
| 71 | The Outlaws | Les hors-la-loi |
| 72 | The Desperadoes | Brutes épaisses |
| 73 | ??? | ??? |
| 74 | Team Zoolan | Zoolan Team |
| 75 | Royal Academy??? | Royal Academy ??? |
| 76 | Zeus??? | Zeus ??? |
| 77 | Alius Academy??? | Alius Academy ??? |
| 100 | The Top Temps | Temporaires grégaires |
| 101 | The Wrap Chores | Champions cloîtrés |
| 102 | The Bread Knives | Choix corneriens |
| 104 | The Skyrockets | Triplés appliqués |
| 105 | Star-Spangled Bangers | Capitaines cookies |
| 106 | The Raging Balls | Rois de la carotte |
| 107 | The Goalden Eagles | Rêves américains |
| 108 | Whitehouse Wanderers | Polis toqués |
| 109 | The Wichita Linesmen | Ricains malins |
| 110 | The Hat-Tricks | Talents lambineux |
| 111 | The Fine Shrines | Prophètes en fête |
| 112 | The Red Cardinals | Sages intrépides |
| 113 | The Currant Buns | Foot à lier |
| 114 | Beach Volley Ballers | Sables mouvants |
| 115 | The Goal Crabbers | Rebelles relax |
| 117 | The Native Americans | Pénal tipi |
| 118 | Hit and Myth | Mythe et rixe |
| 119 | The Back of the Nets | Poissons pas nés |
| 120 | Team Tea | L’attaque des scones |
| 121 | The Monk Keys | Moines au carré |
| 124 | The Ski Masks | Skieurs masqués |
| 125 | The Temple Tantrums | Pureté étincelante |
| 126 | The Royal Pains | Royauthé |
| 127 | Team Foolery | Fous de la reine |
| 128 | The Zenzitive Zouls | Pieux menteurs |
| 129 | The No Eye Deers | Caribous à bout |
| 131 | The Jolly Dodgers | Crevettes vedettes |
| 132 | The Lemon Squeezies | Dribbleurs trompeurs |
| 133 | The Vinal Whistles | Onze champêtre |
| 134 | The Icy Clearlys | Sales mômes de neige |
| 135 | Renaissance | Renaissance |
| 136 | The Model Citizens | Défilé de buts |
| 137 | Go On My Venisons | Longs cornus |
| 138 | The All Whites | Blancs comme neige |
| 139 | The North Goals | Buteurs du Nord |
| 140 | The Keepsie-Uppies | Ndamba rythmé |
| 141 | The Evergreens | Talents en fleur |
| 142 | The Sub Maroons | Sombreros de la mer |
| 143 | The 4-4-2s | Quinquins requinqués |
| 144 | The Goal Sharks | Bonnes vibrations |
| 145 | Fee Fi Fo Fun! | Gargattaquants |
| 146 | The Foul Cowls | Démons et merveilles |
| 147 | The Party Line | Rôlistes footistes |
| 148 | The Red Noses | Cerfs-volants |
| 149 | The Hart Breakers | Cerfs à rien |
| 150 | The Jam Jars | Pieds gauches |
| 151 | The Goalden Hinds | Daguets au taquet |
| 153 | The Rooster Rulers | Taureaux retors |
| 154 | The Tea Leaves | Secret de la lucarne |
| 155 | The Cheeky Tricks | Panosses féroces |
| 156 | The Boaters | Frégate scélérate |
| 157 | The Clothesline Crew | Catcheurs dribbleurs |
| 158 | The Long Faces | Visages graves |
| 159 | The Deep Sea Divers | Gambettes d’attaque |
| 160 | The Non-Prophets | Illuminés illettrés |
| 161 | The Stag Knights | Dessert & dédain |
| 162 | The Dog & Bones | Libéros réglos |
| 163 | The China Plates | Frappes à la trappe |
| 164 | The Half Inches | Catenaccio avec brio |
| 165 | The Edited Highlights | Ébouriffés méchés |
| 166 | The Beach Bombers | Héros de la planche |
| 167 | The Sunburns | Passeurs de barre |
| 168 | The Easy Coasters | Beaux rouleaux |
| 169 | The Par Sons | Fossé aux moines |
| 170 | The Sweepers | Ailiers cannés |
| 171 | The Orkids | Dahlias fadas |
| 172 | The Hind Legs | À la daim glinglin |
| 173 | The Goal Hangers | Arapèdes rapides |
| 174 | The Captains | Capitaines mollasses |
| 175 | The Scrappers | Une-deux reuleuleu |
| 176 | The Baker’s Eleven | Ravageurs rageurs |
| 179 | The Equalisers | Boulets boucanés |
| 180 | The Brown Breads | Tirs obus |
| 181 | The Tousled Tusslers | Cheveux de bataille |
| 182 | The Mardy Grrarrs | Poux de choux |
| 183 | The Underdogs | Barda de combat |
| 184 | The Whirlpools | Riders du ballon rond |
| 185 | The Far-Eastenders | Ballons d’Orient |
| 186 | The Offside Traps | Rawette d’athlète |
| 188 | The Feint Harted | Faons fanfarons |
| 189 | The Donkey Hays | Champs de vision |
| 190 | The Arabian Knights | Des airs d’Orient |
| 191 | The Biker Strikers | Motards footards |
| 192 | The Toe-Pokes | Fous guéris aguerris |
| 193 | The Tough Tacklers | Kickers éclairs |
| 194 | The Comeback Kids | Kenavo les rigolos |
| 195 | The Onion Bags | Tchots poteaux |
| 196 | The Little Rippers | Les babas du bahut |
| 197 | The Midfield Generals | Pinzuti pointus |
| 198 | The Pinecones | Mirifique botanique |
| 199 | The Frost Biters | Passe-montagnes |
| 202 | The Corner Flags | Ch’tis ballonnés |
| 203 | The Local Derbies | Onze des chèvres |
| 204 | The Sandballers | Surfeurs frimeurs |
| 205 | The Sharp Shooters | Tiguidou caribou |
| 206 | The Goal Poachers | Ti ponts |
| 207 | The Playmakers | Gros schtarffs |
| 208 | The Snow Jokes | Butors givrés |
| 209 | The Heavy Reins | Taupes modèles |
| 210 | The Mad Hatters | Tutti frutti |
| 211 | The Animal Crackers | Pagaille animale |
| 212 | The Praymakers | Divine confrérie |
| 213 | The Kyoto Pokes | Boute-en-train zen |
| 214 | The Friar Ballers | Zeste de plénitude |
| 215 | The Hospital Balls | Merlans plan-plan |
| 216 | The Chocolate Mooses | Wapitis sans pitié |
| 217 | The Phony Headers | Écouteurs farceurs |
| 218 | The Icy Wasters | Pointes de l’iceberg |
| 219 | The April Fools | Prolongations à fond |
| 220 | The Pastor Bests | Guides clairvoyants |
| 221 | The Butcher’s Hooks | Toque olé |
| 222 | The Bootanists | Libéros écolos |
| 223 | The Hay Makers | Poulailler bigarré |
| 224 | The Toby Jugs | Canonniers musclés |
| 225 | Hat-Trick or Treat | Monstres et zizanie |
| 226 | The Teacher’s Pets | Ni feintes ni touches |
| 227 | The Card Sharps | Carré d’as |
| 228 | The Cattle Nine Tails | Tracteurs poussifs |
| 229 | The Goal Lubbers | Cabillauds rigolos |
| 230 | The Mexican Waves | Creux de la vague |
| 231 | The Route Ones | Les polis gones |
| 232 | The Elementary School | Cours élémentaire |
| 234 | The Country Club | Buteurs bucoliques |
| 235 | The Petrolheads | Fous du drift |
| 236 | Go On My Sunglasses | Plus belle la vue |
| 237 | The Holy Rollers | Reclus téméraires |
| 238 | The Sandal Vandals | Rude solitude |
| 239 | The Holey Robes | Sacrés sages |
| 240 | The Porkie Pies | Remontée effrontée |
| 241 | The Off Ciders | Les moissons du cåur |
| 242 | The Tractor Beams | Petits pois primeur |
| 243 | The Cream Crackers | Terreurs du terrain |
| 244 | The Babbling Brooks | Coup de pied pelé |
| 245 | The Mandarin Mob | Crampons laqués |
| 247 | The Trippy Tacklers | Singes pèlerins |
| 248 | Zodiac Attack | Footeux du zodiaque |
| 249 | The Horror Scopers | Horoscopistes |
| 250 | The Dirty Divers | Plongeurs sans pleurs |
| 251 | The Quay Players | Prédateurs des mers |
| 252 | The Mermaids | Sirènes souveraines |
| 253 | The Bacon and Eggs | Droit au but |
| 254 | The Hit & Misses | Passeurs passables |
| 255 | The Odd Balls | Ballons ballots |
| 256 | The Rain Dears | Rennes du beau jeu |
| 257 | The Sleighers | Élans de sympathie |
| 258 | The Raindoes | Arcs-en-cerf |
| 259 | The Rusty Stanchions | Plancton planqué |
| 260 | The Slick Stepovers | Helvètes à la raclette |
| 261 | The Doe-Si-Does | Nara-biscottés |
| 262 | Ehime Zing | Tonnerres de Brest |
| 263 | The Polar Scorers | Virtuoses polaires |
| 264 | The Antlers | Daims domptés |
| 265 | The Apples and Pears | Francs tireurs |
| 266 | The Bad Habits | Prêcheurs pêchus |
| 267 | Buck ’n’ Broncos | Pieds de biche |
| 268 | Shinobi Strikers | Ninjaponais |
| 269 | The Knights Tempura | Sans sushi |
| 270 | The Hoolig Hens | Phase de poules |
| 271 | The Free-Range Kicks | Graines de champion |
| 272 | The Stone Walls | Coureurs des champs |
| 273 | The Does and Don’ts | Hères sans but |
| 274 | The Tin Tacks | Lumières du foot |
| 275 | The Perminators | Petits frisottis |
| 276 | The Bumble B Team | Vendange sportive |
| 277 | The Surfer Dudes | Surfeurs survitaminés |
| 278 | The Goal-Hang Tens | Danse avec la vague |
| 280 | Shack Tactics | Des gars houleux |
| 281 | The Tankers | Rameurs sans peur |
| 282 | The Sleet and Greets | Battus en neige |
| 283 | The Carnival Queens | Reines de Rio |
| 284 | The Little Canaries | Petits canaris |
| 285 | The Northern Souls | Frêles frimeurs frileux |
| 286 | The Ice Caps | Gelée royale |
| 288 | The Winter Wonders | Glaçons polissons |
| 289 | The Cold Shoulders | Banquise bancale |
| 290 | The Net Busters | Crampons blinquants |
| 291 | The Football Nuts | Panique organique |
| 292 | The Penalty Foxes | Canards entraînés |
| 293 | The Salty Sea Dogs | Langueur océane |
| 294 | The Striking Vikings | Drakkar boréal |
| 295 | Divinal Whistles | Force tranquille |
| 296 | Paws United | AS chien et chat FC |
| 297 | The Ship Shapers | Marins d’eau douce |
| 298 | The Sailor Souls | Pêcheurs menteurs |
| 299 | The Overboards | Matelots zigotos |
| 300 | The Hatchet Men | Chlorophylle en péril |
| 301 | The Pinalists | Mondial végétal |
| 302 | The Techin’ Crew | Infomaniaques |
| 304 | The Inkredibles | Les encroyables |
| 305 | The Pyramidfielders | Crocodiles du Nil |
| 306 | The Six Yard Boxes | Insolents de l’isula |
| 307 | The Turtle Doves | Pourfendeurs du filet |
| 308 | The Going Fir Goals | Tri au but |
| 311 | The Crystal Ballers | Dames soleil |
| 312 | The One-Twos | Mouligas pugnaces |
| 313 | The Firs Eleven | Bouffées d’oxygène |
| 314 | Team Tundra | Tiki-taka de la taïga |
| 315 | The Shear Skills | Semeurs partis |
| 316 | The Grin Reapers | Équipe dent-fer |
| 320 | Raimon Football Club | Club de foot Raimon |
| 321 | The Forces of Nature | Forces de la nature |
| 322 | The Deck Collectors | Mauvaise pioche |
| 323 | The Packrats | Main gagnante |
| 324 | The Card | Cartes |
| 325 | The Tournamentalists | Triomphat. d’ailleurs |
| 326 | The Enterbrainers | Fans d’Enterbrain |
| 327 | CoroCoro Kids | Fans de CoroCoro |
| 330 | The Minnows | Roillés pas rouillés |
| 331 | The Flash Mob | Foule éclair |
| 332 | The Hoofers | Yeux de biche |
| 333 | Westward Wanderers | Sages voyageurs |
| 334 | The Tofuligans | Tofutballeurs |
| 335 | The Headbangers | Métalleux piteux |
| 336 | GMA-01 | GMA-01 |
| 337 | GMA-02 | GMA-02 |
| 338 | Gemini S | Tempête S |
| 339 | Gemini X | Tempête X |
| 340 | Epsilon A | Epsilon A |
| 341 | Epsilon Z | Epsilon Z |
| 342 | Advanced Epsilon G | Epsilon + G |
| 343 | Advanced Epsilon F | Epsilon + F |
| 344 | Prominence N | Prominence N |
| 345 | Prominence B | Prominence B |
| 346 | Diamond Dust C | Diamond Dust C |
| 347 | Diamond Dust I | Diamond Dust I |
| 348 | Genesis K | Genesis K |
| 349 | Genesis Q | Genesis Q |
| 350 | Chaos D | Chaos D |
| 351 | Alius Aces | As d’Alius |
| 400 | The Express Trainers | Maîtres d’exercice |
| 401 | The Express Trainers | Maîtres d’exercice |
| 402 | The Express Trainers | Maîtres d’exercice |
| 403 | The Express Trainers | Maîtres d’exercice |
| 404 | The Express Trainers | Maîtres d’exercice |
| 405 | The Express Trainers | Maîtres d’exercice |
| 406 | The Express Trainers | Maîtres d’exercice |
| 407 | The Express Trainers | Maîtres d’exercice |
| 408 | The Sun Visors | Renards du désert |
| 409 | Spod Squad | Otakus au taquet |
| 410 | The Player Menagerers | Échappés du zoo |
| 411 | The Board Treaders | À fond les ballons |
| 412 | Spikes ’n’ Specs | Taupes hérissées |
| 413 | Huffs ’n’ Hats | Belles et grincheux |
| 414 | The Natty Noggins | Couvre-chefs chics |
| 415 | Beasts and Burdens | Animarmots |
| 416 | Band of Belters | Orchestre braillard |
| 417 | The Body Slammers | Cocktail pugilat |
| 418 | Cowgirls and Indians | Nanavajos |
| 419 | Do! S! A! | Amérirsutes |
| 420 | The Culture Vultures | Culture but |
| 421 | Bazaar Combination | Bazar bizarre |
| 422 | The Niche Guys | Violons dingues |
| 423 | Hoodies and Goodies | Babas goules |
| 424 | Piles of Styles | Alterna-tifs |
| 425 | Spod-You-Like | Beautés en touche |
| 426 | The Express Trainers | Maîtres d’exercice |
| 427 | The Express Trainers | Maîtres d’exercice |
| 428 | The Express Trainers | Maîtres d’exercice |
| 429 | The Express Trainers | Maîtres d’exercice |
| 430 | The Express Trainers | Maîtres d’exercice |
| 431 | The Express Trainers | Maîtres d’exercice |
| 432 | The Neverlanders | Micmac attaque |
| 433 | The Mixed Baggers | Bric-à-bras cassés |
| 434 | The Fashionistars | Cosmodèles |
| 435 | Beauties and Beasts | Élégantes toilettes |
| 436 | Headphone Honchos | Zigotos libéros |
| 437 | Curl Up and Dye | Afros jojos |
| 438 | The Gravy Trainers | Émancipateurs d’entr. |
| 439 | The Gravy Trainers | Émancipateurs d’entr. |
| 440 | The Gravy Trainers | Émancipateurs d’entr. |
| 441 | The Gravy Trainers | Émancipateurs d’entr. |
| 442 | The Gravy Trainers | Émancipateurs d’entr. |
| 443 | The Gravy Trainers | Émancipateurs d’entr. |
| 444 | The Gravy Trainers | Émancipateurs d’entr. |
| 445 | The Gravy Trainers | Émancipateurs d’entr. |
| 446 | The Gravy Trainers | Émancipateurs d’entr. |
| 447 | The Gravy Trainers | Émancipateurs d’entr. |
| 448 | The Gravy Trainers | Émancipateurs d’entr. |
| 449 | The Gravy Trainers | Émancipateurs d’entr. |
| 450 | The Zoopernaturals | Occultes sauvages |
| 451 | The Crypt-O-Zoologists | Animaux furtifs |
| 452 | The Poultrygeists | Ectoplasmanimaux |
| 453 | The Arcanimals | Arcanimaux |
| 454 | The Brainspotters | Cyber-culte |
| 455 | The Robot Warriors | Guerriers robots |
| 456 | The Saddo Puppets | Marionéthique |
| 457 | Battledorks | Drones de fer |
| 458 | Moo-Jitsu | Ninjardins |
| 459 | Silage but Deadly | Bataillon bétaillé |
| 460 | The Cattle Rustlers | Shuri-canes |
| 461 | The Martial Oo-Artists | Pastorale martiale |
| 462 | Kirkwood Corinthians | Kirkwoodyssée |
| 463 | Ajax Kirkwood | Ajax Kirkwood |
| 464 | Kirkwood Kerberos | Cerbères de Kirkwood |
| 465 | Olympiakos Kirkwood | Olympique de Kirkwood |
| 466 | The Beluga Cavaliers | Chevaliers de Beluga |
| 467 | Clare & Present Danger | Éclairs et Claire |
| 468 | Balcke the Net | Sam et le feu |
| 469 | The Arkew Icers | Fratrie frappée |
| 470 | Wittz’ End | Wittz et bienfait |
| 471 | Dvalin Disguise | Dvalin cognito |
| 472 | The Diamond Dos | Gazelle rebelle |
| 473 | The Foxy Laddies | Renards goguenards |
| 488 | Fallen Zeus | Ultra Zeus |
| 500 | Neo Royal | Royal Ac. unifiée |
| 501 | Team Canon | Équipe Canon |
| 502 | Alius A | Alius A |
| 503 | Grown-Ups | Adultes |
| 504 | National Team A | Meilleurs du pays A |
| 505 | Inazuma 08 | Best of Inazuma 1 |
| 507 | Front & Back Kings | Cloître Academy A |
| 508 | Little Team | Lilliputiens |
| 509 | Old Kirkwood | Bon vieux Kirkwood |
| 510 | FF Regional Pick A | Sél. qualif. FF A |
| 511 | FF National Pick A | Sél. tournoi FF A |
| 512 | Gods And Aliens | Ciel et Univers |
| 513 | Dark’s All Stars | Favoris de Dark |
| 514 | Team Blaze | Équipe S. Blaze |
| 515 | Alius B | Alius B |
| 516 | Cutesy A | Mignonnes A |
| 517 | National Team B | Meilleurs du pays B |
| 518 | Inazuma 09 | Best of Inazuma 2 |
| 519 | National Youth A | Jeunes du pays A |
| 520 | Front & Back Kings B | Cloître Academy B |
| 521 | Glasses A | Lunettes A |
| 522 | Foreign Students | Expatriés |
| 523 | FF Regional Pick B | Sél. qualif. FF B |
| 524 | FF National Pick B | Sél. tournoi FF B |
| 526 | Team Inazuma A | Inazuma A |
| 527 | Raimon Subs A | Ultra Raimon A |
| 529 | Super Otaku | Super Otaku |
| 530 | Advanced Occult | Occulte + |
| 531 | Super Triple C | Super Triple C |
| 532 | Advanced Kids | Inazuma KFT + |
| 533 | Benchers 1 | Chauffeurs de banc 1 |
| 534 | Benchers 2 | Chauffeurs de banc 2 |
| 535 | Benchers 3 | Chauffeurs de banc 3 |
| 536 | Benchers 4 | Chauffeurs de banc 4 |
| 537 | Benchers 5 | Chauffeurs de banc 5 |
| 538 | Benchers 6 | Chauffeurs de banc 6 |
| 539 | Masked Men A | Masques A |
| 540 | Masked Men B | Masques B |
| 541 | Strange Guys A | Types suspects A |
| 542 | Strange Guys B | Types suspects B |
| 543 | Raimon Subs B | Ultra Raimon B |
| 544 | National Youth B | Jeunes du pays B |
| 545 | Glasses B | Lunettes B |
| 546 | Cutesy B | Mignonnes B |
| 548 | Team Inazuma B | Inazuma B |
| 549 | Adv. Secret Service | Services secrets + |
| 550 | New Alpine | Néo Alpin |
| 551 | New Cloister | Néo Cloître |
| 552 | New Fauxshore | Néo Fauxshore |
| 553 | New Mary Times | Néo Mary Times |
| 554 | New Royal Redux | Néo Nouv. Roy. Ac. |
| 555 | New Gemini | Néo Tempête |
| 556 | New Epsilon | Néo Epsilon |
| 557 | New Genesis | Néo Genesis |
| 558 | New Wild | Néo Wild |
| 559 | New Brainwashing | Néo Cybertech |
| 560 | New Otaku | Néo Otaku |
| 561 | New Royal Academy | Néo Royal Academy |
| 562 | New Shuriken | Néo Shuriken |
| 563 | New Farm | Néo Terria |
| 564 | New Kirkwood | Néo Kirkwood |
| 565 | New Zeus | Néo Zeus |
| 566 | International United | Collectif mondial |
| 567 | International Allstars | Sélection mondiale |
| 568 | Asia United | Collectif asiatique |
| 569 | Asian Allstars | Sélection asiatique |
| 570 | Europe United | Collectif européen |
| 571 | European Allstars | Sélection européenne |
| 572 | South America United | Coll. sud-américain |
| 573 | S. American Allstars | Sélec. sud-américaine |
| 574 | The Blastrologers | Suprastrologues |
| 575 | The Motor Toters | Dingues de vitesse |
| 576 | The Gangs of Four | Clubs de quatre |
| 577 | Rip Curlers Redux | Forbans fortissimes |
| 578 | The Zoo Keepers | Boules de poils |
| 579 | W. Japan Wednesday | Japon de l’ouest |
| 580 | E. Japan Orient | Japon de l’est |
| 581 | The Ice Queens | Beautés glaciales |
| 582 | The Clown Princes | Pierrot le foot |
| 583 | Piston Berryz | Piston Berryz |
| 584 | The Card | Cartes |
| 585 | Ultrasquad Omega | Brigade ultime |
| 586 | Real Alius | Alias Alius |
| 587 | The Doppelgangers | Sosies maléfiques |
| 588 | The Old Baseball Club | Stars de la batte |
| 589 | Inazuma Town | Les Locaux |
| 590 | The Stonewall Stylers | Coupes Caleb |
| 591 | Raimon I | Raimon I |
| 592 | Champions | Champions |
| 593 | Under Twelves | Gamins de l’infini |
| 594 | The Cutie-Pies | Champ-mignons |
| 595 | The Dribbling Siblings | Alliance fraternelle |
| 596 | The Zing Dynasty | Énerginseng |
| 597 | The Wrong Crowd | Mauvaises graines |
| 598 | The Ninja Infringers | Shinobis qui rient |
| 599 | The Windies | L’air de rien |
| 600 | The Woods | Hommes des bois |
| 601 | The Fires | Feux follets |
| 602 | The Mountains | Terre à terre |
| 603 | Flying Forwards | Avants célestes |
| 604 | Mercurial Midfielders | Milieux capricieux |
| 605 | Doughty Defenders | Défenseurs valeureux |
| 606 | Canny Keepers | Gardiens malins |
| 607 | Brawn to Be Wild | Cohorte sauvage |
| 608 | Inazuma 10 | Best of Inazuma 3 |
| 609 | Group A Allstars | Sélection groupe A |
| 610 | Group B Allstars | Sélection groupe B |
| 611 | Africa United | Collectif africain |
| 612 | American Allstars | Sélection américaine |
| 613 | Chaos Returns | Nouveau Chaos |
| 614 | Adv. Neo National | Néo Japon + |
| 615 | TEST TEAM 615 | ÉQUIPE TEST 615 |
| 616 | TEST TEAM 616 | ÉQUIPE TEST 616 |
| 617 | TEST TEAM 617 | ÉQUIPE TEST 617 |
| 618 | TEST TEAM 618 | ÉQUIPE TEST 618 |
| 619 | TEST TEAM 619 | ÉQUIPE TEST 619 |
| 620 | The Belters | Cravacheurs farceurs |
| 621 | Herds of Nerds | Troupeau d’intellos |
| 622 | The Absolute Legends | Légendes suprêmes |
| 623 | Allstar Supernova | Sélection ultime |
| 624 | Dark Angels 2 | Anges noirs 2 |
| 625 | The Kaleidoscopes | Kaléidoscopes |
| 626 | The Firestorm Bolts | Feu céleste |
| 627 | The Blizzard Blasts | Glace explosive |
| 628 | Chaos Angels | Anges du Chaos |
| 629 | Gaia | Gaia |
| 630 | The God Squad | Messagers de Zeus |
| 631 | Keep it in the Family | Affaire de famille |
| 632 | The Dork Emperors | Empereurs couards |
| 633 | Balls of Fire | Boules de feu |
| 634 | Liquid Football | Raid marée |
| 635 | The Foul Players | Crâneurs de malheur |
| 636 | La Crème de la Crème | Fine fleur |
| 637 | The Gentle Giants | Gentils géants |
| 638 | The Bombshells | Beautés explosives |
| 639 | The Bolting Beaus | Élégants foudroyants |
| 640 | The Cool Customers | Coquins coquets |
| 641 | The Baldboys | Garnison dégarnie |
| 642 | The Tiki-Taka Troupe | Super talents |
| 643 | The Completionists | Apothéose |
| 644 | Level Flyve | Super Five |
| 645 | The Ugly Muggers | Agresseurs sans cåur |
| 646 | The Space Cadets | Cadets de l’espace |
| 647 | Solely Goalies | Gardiens volants |
| 648 | The 2010 Champs | Champions 2010 |
| 649 | The Fanboy Favourites | Équipe des fans |
| 650 | The Dark Horses | Stupéfacteurs |
| 651 | The Munchkins | Pitchounettes |
| 652 | The Elementalists | Élémentors |
| 653 | Raimon II | Raimon II |
| 654 | Côtes du Raimon | Costazuma |
| 655 | The Specialists | Spécialistes puristes |
| 656 | The Penguin Emperors | Empereurs manchots |
| 657 | The Hard Headers | Casqueurs casqués |
| 658 | The Taskmaskers | Balles masquées |
| 659 | The Ghoul Hangers | Institut Terreur |
| 660 | The I’maloser Eleven | Onze de bronze |
| 661 | The Evans Eleven | Onze de Mark |
| 662 | The Sharp Enders | Onze de Jude |
| 663 | The Real Inazuma | Inazuma en force |
| 664 | Int’l Allstars Redux | Nouv. sélec. mondiale |
| 665 | Neo Raimon | Néo Raimon |
| 666 | Ogre Redux | Nouveaux Ogres |
| 667 | The Fantasistas | Héroïq. fantaisistes |

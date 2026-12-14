"""Longer Read and Think material. Source numbers match content.py. Videos were located by search; none were watched."""
def V(i,title,task): return dict(id=i,title=title,task=task)
ATH=V("ar8S6virCwM","TED-Ed: A day in the life of an ancient Athenian","Write two things you notice about how a Greek city-state ran itself.")
CC5=V("Q-mkVSasZIM","Crash Course World History 5: The Persians and Greeks","Write one difference between how Persia and the Greeks were governed.")
ARCH=V("0v86Yk14rf8","TED-Ed: The real story behind Archimedes' Eureka!","This is about a different job Archimedes did. Write what it shows about his skills and Syracuse.")
SILK=V("vn3e37VWc0k","TED-Ed: The Silk Road","Write two things that traveled between places, and how they moved.")
PUNIC=V("ex0ZtLjsQQg","World History Encyclopedia: An introduction to the Punic Wars","Watch from 12:59 for the third war. Write one reason Carthage was in a weak position.")
SOLD=V("P5e7cl19Ha0","TED-Ed: A day in the life of a Roman soldier","Write two things a Roman army could do that would matter in a siege.")
CC7=V("ylWORyToTo4","Crash Course World History 7: Mandate of Heaven and Confucius","Write what a ruler had to do to keep the right to rule.")
CONF=V("wFt_VGG0kJU","TED-Ed: Who was Confucius?","Write one idea about how leaders should act. Compare it with Han officials in the reading.")
WROME=V("RkPjf01oOdk","What caused the fall of the Western Roman Empire?","Write two causes the video gives. Circle the one you think is stronger.")
CC10=V("oPf27gAup9U","Crash Course World History 10: The Roman Empire. Or Republic?","Write one change in who held power in Rome.")
BYZ=V("Okph9wt8I0A","TED-Ed: The rise and fall of the Byzantine Empire","Write one strength of the empire and one thing that weakened it.")
MONG=V("wUVvTqvjUaM","TED-Ed: The rise and fall of the Mongol Empire","Write one way the Mongols gained power and one thing that moved across their lands.")
AZT=V("_-96fKZGQVs","Khan Academy: The Aztec Empire","Write two facts about how the Aztec Empire was organized.")
INCA=V("UO5ktwPXsyM","TED-Ed: The rise and fall of the Inca Empire","Write two problems or strengths of the Inca Empire.")

# n: (deeper reading, read video, think video, 3 read questions, 2 extra think questions)
R={
1:([("Philip II of Macedon won at Chaeronea in 338 BCE and then held power over Greece. He was assassinated two years later.",[2]),
    ("Losing to Macedon did not end all Greek resistance. In 268 BCE Athens joined Egypt and Sparta against the Macedonian king Antigonus II. Athens lost that war.",[2]),
    ("Rome took over Greece in 146 BCE. In 86 BCE the Roman general Sulla besieged and sacked Athens after it sided with one of Rome's enemies.",[2])],
   ATH,ARCH,["Who won at Chaeronea, and what changed for the Greek cities afterward?","Give one example of Athens resisting after 338 BCE. How did it end?"],
   ["Was Greek freedom lost in one moment or in steps? Use two dates.","How does the video add to what you know about Syracuse?"]),
2:([("Tyre stood on an island and was a base for the Persian fleet, so Alexander did not want to leave it behind him.",[6]),
    ("His army began a causeway of rock, timber and rubble in January 332 BCE. Work went well in shallow water near land and got harder farther out.",[6]),
    ("Tyrians rowed out in small boats and attacked the builders.",[6])],
   CC5,SILK,["Why did Alexander think Tyre was too important to skip?","What made the causeway harder to build as it got longer?"],
   ["How did the Tyrians fight back? Why was that a smart choice?","Connect the video to Persia: why do roads matter to a large empire?"]),
3:([("In 150 BCE Carthage lost an army while fighting the Numidian king Masinissa. Rome used this as a reason for war and declared it in 149 BCE.",[9]),
    ("Rome ordered Carthage to disarm and move inland. Carthage refused and prepared for a long siege. In 148 BCE its fire ships burned Roman ships, and disease hit the Roman camp.",[9]),
    ("In 147 BCE the general Scipio built a stone barrier that closed the harbor. Carthage could not get supplies by sea. It fell in spring 146 BCE and its people were enslaved.",[9])],
   PUNIC,SOLD,["What did Rome demand, and why did Carthage refuse?","Put these in order: harbor closed, war declared, city falls. Add a year to each."],
   ["Carthage had some successes in 148 BCE. Why were they not enough?","What does the soldier video add about why Rome could keep a siege going?"]),
4:([("After Emperor Zhang died in 88 CE, corrupt officials began to take control of the government.",[13]),
    ("Two large revolts broke out in 184 CE. The emperor then gave military commanders control of their own provinces, which began a long struggle for power.",[13]),
    ("A general named Dong Zhuo later replaced one child emperor with another. In 220 CE the last Han emperor gave up the throne, and China split into Wei, Shu and Wu.",[13])],
   CC7,CONF,["Why could giving generals control of provinces be dangerous?","Who really held power when the emperor was a child? Use one detail."],
   ["Which came first, weak government or revolt? Explain with dates.","Which idea from a video would the Han leaders have needed most?"]),
5:([("The emperor Diocletian divided the empire. The eastern half was later centered at Constantinople.",[16]),
    ("The western half faced outside attacks. The Roman army was badly beaten at Adrianople, and Goths under Alaric sacked Rome in 410 CE.",[16]),
    ("The Vandals captured Carthage, so Rome lost money from North Africa that helped pay the army. In 476 CE Odoacer removed the young emperor Romulus Augustulus.",[16])],
   WROME,CC10,["How could losing tax money weaken an army?","Name two events before 476 that show the west was in trouble."],
   ["Sort your causes: which came from inside and which from outside?","How does a change in who holds power affect whether people trust a government?"]),
6:([("Three lines of walls protected the land side of Constantinople, about 6.5 kilometers long.",[17]),
    ("The defenders were far outnumbered. One witness counted fewer than 5,000, while historians today estimate 60,000 to 80,000 Ottoman troops.",[17]),
    ("The Ottomans moved about 70 ships over land into the harbor called the Golden Horn. The attack began April 6 and the city fell May 29, 1453.",[17])],
   BYZ,WROME,["Why were numbers a problem for the defenders?","How did moving ships over land surprise the city?"],
   ["Which mattered more: cannons, numbers or ships? Defend your choice.","Compare the fall of the west in 476 with 1453. What is alike or different?"]),
7:([("A Mongol ruler sent his brother Hulegu west in 1251. The Abbasid caliph refused to send him troops and answered defiantly.",[18]),
    ("In January 1258 the Mongols broke dykes and flooded the caliph's army camp. They broke through the walls within days, and the caliph surrendered on February 10.",[18]),
    ("Nobody knows how many people died. Historians also disagree about how much the fall changed, and one points out that large libraries reopened within two years.",[18])],
   MONG,SILK,["How did water and the river system affect the siege?","Why should a reader be careful with death numbers from this event?"],
   ["What evidence supports 'the fall mattered a lot'? What pushes back?","Which of the things in the Silk Road video need safe cities?"]),
8:([("Xiangyang and Fancheng faced each other across the Han River, joined by a floating bridge. The Song sent supplies by boat.",[21]),
    ("The Mongols built forts downriver to block those boats. In 1269 they defeated a Song relief fleet.",[21]),
    ("The cities still held out until engineers sent from Persia built counterweight trebuchets. Fancheng fell first, and Xiangyang's commander surrendered in 1273.",[21])],
   MONG,SILK,["Why was the river so important to the two cities?","What did the Mongols try before the new trebuchets?"],
   ["Was the trebuchet the only reason the cities fell? Give two causes.","How can a technology travel from one end of Asia to the other?"]),
9:([("Tenochtitlan led an alliance of three cities formed after a war in 1428.",[23]),
    ("Cortes landed in 1519 with about 500 men. After fighting the Tlaxcalans, he made them allies, and very large numbers of them later joined the siege.",[23]),
    ("Smallpox struck in 1520 and killed the new leader, Cuitlahuac. In 1521 the attackers put warships on the lake and broke the aqueduct that carried fresh water.",[23])],
   AZT,INCA,["Why would some peoples join Cortes against Tenochtitlan?","Why was breaking the aqueduct serious for a city in a salty lake?"],
   ["Could 500 Spaniards have won alone? Use two pieces of evidence.","Compare the Aztec and Inca: name one shared weakness or one difference."]),
10:([("After the ruler Wayna Qhapaq died in 1528, his sons Waskar and Atahualpa fought for years. Atahualpa won, but not everyone accepted him.",[26]),
    ("Many conquered peoples resented taxes, forced moves and a religion put on them. Some later fought on the Spanish side.",[26]),
    ("At Cajamarca the Spanish ambushed and captured Atahualpa. He paid a huge ransom and was still executed in 1533. Cusco was taken that November.",[26])],
   INCA,AZT,["How did the civil war leave the empire weak?","Why would a conquered people help an invader?"],
   ["Rank civil war, disease and resentment. Explain your first choice.","Compare the Inca and Aztec: what pattern do you see in how they fell?"]),
}

DOCS={1:"1K49CagT2BjZd-UxvVxjVWZFOjFoDEq92k0BdUd24o3M",2:"1OSrWWhh0OHil2ADzTzaKqF3AiAE9KME7ZLt2M9s6Oao",3:"18FGpNMV3449sxJNOQXVb5zjdtEqmZfqZa-zLPSMuXJo",4:"1zJz8irWVD8TRGX2BHSbbMYeF2ty0vYggBZrO0M84bc4",5:"1fQfPkAG_tNG2aFFBfn2OkIUvffkJ3lrM8n7kRP71_r0",6:"1z0jO3vqSKDMEEosf37jh67v6OpiJnZDhr9nvBaZIf60",7:"1gdxzmbCflF98FmBD0qHiXo6MdUToCvtzRTTHPBPKolo",8:"1HIsmiqJ4O1dXKiwcza_-gDtu8euKiXhBn7OSKOEtM6s",9:"1J4YA3IYwH2gbv5s9LqopsQjxvha1pWQKxEolKa-I5g8",10:"1bdH3g9z7g5wqYUjkzyOQCq2ioz0gCC-UzO47cRMI4ys"}
def copy_url(n): return f"https://docs.google.com/document/d/{DOCS[n]}/copy"
# Answer look-fors for read questions 1 and 2 and the two extra think questions
KEYS={1:["Philip II won; Greek cities came under Macedonian power.","Athens fought Antigonus II from 268 BCE and lost.","Steps: 338 then 146 BCE (86 BCE also counts).","Answer must name a detail from the video and one from the reading."],
2:["Tyre was a base for the Persian fleet.","Deeper water farther out, plus attacks from boats.","Attacks by boat; the city's strength was the sea.","Roads carry messages and officials across long distances."],
3:["Disarm and move inland; Carthage refused.","War declared 149, harbor closed 147, city falls 146 BCE.","Rome closed the harbor and beat the outside army.","An organized army that could keep working and supplying itself."],
4:["Commanders gained their own armies and land.","Officials or generals such as Dong Zhuo.","Corrupt government was noted after 88 CE; revolts came in 184 CE.","Any idea from either video, tied to a Han detail."],
5:["Less money to pay soldiers.","Any two: Adrianople, sack of Rome in 410, loss of Carthage.","Outside: Goths, Vandals. Inside: money, leadership.","Reasoned opinion with one example."],
6:["Fewer than 5,000 against a far larger army; long walls.","Ships got into the harbor another way.","Any choice with a fact as support.","Alike: an emperor's rule ended. Different: a siege in 1453."],
7:["Broken dykes flooded the army camp and routed it.","Totals are unknown and some claims are inflated.","For: caliph executed and city taken. Against: libraries reopened.","Trade needs safe roads, markets and stops."],
8:["It carried the cities' supplies.","Downriver forts, beating a relief fleet, and a long blockade.","No: blockade, lost relief and surrender terms also mattered.","Rulers sent engineers across their linked lands."],
9:["Rivals and enemies wanted to end Tenochtitlan's power.","The lake water was salty, so the city needed the aqueduct.","No: allies, smallpox, ships and cut water.","Both faced disease and local enemies; details differ."],
10:["Fighting split loyalties and weakened the army.","They resented taxes, forced moves and religion.","Any order with a reason from the reading.","Pattern: inside divisions plus invaders and disease."]}

# Activity sheets (sections 3, 4, 5); folder https://drive.google.com/drive/folders/1WuzYVW_2NarcOUl9F1Dw1E-JlLZmvcFk
FOLDER="https://drive.google.com/drive/folders/1WuzYVW_2NarcOUl9F1Dw1E-JlLZmvcFk"
BDOCS="""m1 1-oVgeAjNjOLiFHERNTCB9mBOSzIxWCO7mnb-lEkz3GE
x1_0 1K9TMaM2QgkKdSiI5vg1QSaDrZJft2pKCjRf5CkK98aQ
x1_1 1wRws8pa63fKL_fJbeRD0GLOylgcSb269yvHMk0LAo70
x1_2 1xKQG7beyReYVxi5m7XyCimr5CmXumu1AQsSonmeGmvw
m2 1-XUIeUMpUlRK3NPmGSde1Qimwp-JL64O79r7ww1S7Cg
x2_0 1e7JvTGzFtAky2WYWDgiWBqj3KezRSlawkM2Vv1k6fEU
x2_1 1oVeDMrwnIra8HdYaYGxgc3lLotK8MWiV_MB3i4itmw8
x2_2 1YY8kd05YSzOd3YlsoJ4M0vb2h6y42UpgPTQVgeEBv6k
m3 1xe2uC-a4yRyl5Q52KIGZMjEqcx9An5HQWrQN2aWmfQg
x3_0 1cB_adxZALnItREYBD99zoWGGzgPfp8SuyiOOd2yw_eE
x3_1 1HWS3JK81sexp4kcT9l0klvPARUPEXdAGvqNd4XGdljI
x3_2 1EJnHSMgucQWHcg7EHIVvbUKwePB67zrX_vRzCWAzkB4
m4 1iaP98lNbl2TT3PpU950pnjqzG4wXbDSopAbRWgqcXYQ
x4_0 1dQsV3Rtgw7jQ9vp-lv1nQOMLVXoYMrjB5OLtMubbb0E
x4_1 1K1dxj4UdqKjx-jcmTEzLiwePXwYQxjm-dZSs4lPfjYU
x4_2 1RhIWdJdvc2DkPETE8FSHrYmShrRwt0NibY1gfUT8Tmg
m5 1y1byhPnUOGr4SE7UzxcPUbgZNtfPSIi7HW3ZW-n4cJg
x5_0 112ujxVgk342lRfRFNAZzgaQKCLEWABJ4mGB375ykH94
x5_1 17A3a_usHAPDkB8-P0q8qrknSSxuSYn7IfrFzSFh5g6M
x5_2 1aJG82qnauSH5C9xer5bvGtioCK-K2su4Bzi7nrU8rtQ
m6 1XAo8vJ_gW6TcTtaUucHFQE8J-C8YHQeOn3xx5kalYoc
x6_0 14Nwsn9g4RiepsU5o5Ef5X3UQDGf7_Q_ATMGAczEYVd0
x6_1 1u_BZkXuy3DWUHtbpi0tAqglpe2u_f_AjB7y5_gWW_Js
x6_2 12iBbx07KdPKx7a-v4VhQGNnRH36alKt-webP9nPCPEU
m7 1g8BmyVWlTuMmATiEeHxc8VtYAXIxFuGNpZDEm3PhM40
x7_0 1rjx3okL7XUautRrBnlsX9Gn5jDx5gpU7QbslCBYuSMg
x7_1 13dwVGVVQBZOpRHnMRfmeM9suQRbALvbhvZidMFnGsXA
x7_2 1TfretCIH2E6pB6c8Gv0SJbWSh0xtunHzku9fTNb4fCA
m8 1ZPeY-dwVrmfA_PL5s-_82-ZipZbWmY3z_P-9q_3fEtg
x8_0 1gtwHux8qlYIJ74R14-fKkGZZRlIPAje-_Dz6_zvdr0Y
x8_1 1-np2G_D7q7Ie_SmhJ7uDq2y7Kh5X-w9q3u34sEUoKZY
x8_2 1fY2GefAYlSXjgNXX50y-FYnWFDNf04CJzDbqRgqzyO0
m9 1BrCfB9WT-hZayxp4cODEdxyfL8mDQyGU5-UEtVtooBg
x9_0 18NcaNJLhzZIgrg-as_hV3cKR_d5IbeYkNH-vA7mnpac
x9_1 1car2_aZEM8nuc7wx2W6ASeS4ZHx1IKZLuXqyR74Ay0U
x9_2 18PinOmAx5GhNwMj4cpErRlKP2fdn2TcrMZBROMBv8NI
m10 1HU3Xmm-MZYKaT8x4eQdYNc1dFSxReIT72FKAOvNq1to
x10_0 1XaVw1pcnSKUxFEpuAwU4I7Gd3kMqEeamhQP_0D15n2E
x10_1 1XwtX0zpkrL-I9mL4rabUTyUNqTeLMPc_ERhYKHCnfOQ
x10_2 1gBKUm6i8GGM_8YzhXknpmTTSgo43UBlxSVVCVGDs2_Y"""
BDOCS={k:f"https://docs.google.com/document/d/{v}/copy" for k,v in (l.split() for l in BDOCS.split("\n"))}

# Matched sheets (sheets2.py), folder 'Siege Science Sheets - USE THESE'
FOLDER="https://drive.google.com/drive/folders/1PokXuAj6xM0V-2RpbuJu55Zdy0IF6ThK"
DOCS={1: '1Y1dymjJ5oPxrVW6yjv6r0AYtjLAPEiOwufZ0738iV6w', 2: '135Y1RDVBk7uzOLjlgMtN43vMBvUHm0-aHf9HDNh7-8Q', 3: '1V4FexAiStK7Y7qyeFjnd7ej1XezpflIsP1nzPjNhMvk', 4: '1E50Gjrts4Vw5eAxVokdpR_K8udjMwdoFxcELF7S31yE', 5: '1y65Z0SgJljnw59d52tGm8FLGM-GNiYxcEfbk8nukCE4', 6: '1I5wew7Qf2Z-x7dMZyiwMPVXcv1NHxJ9Qyzdiwm-MsrA', 7: '1WqXVzTgUa5IZ1htahU6l6etSH9pFkZwbKT_vGaSnLk0', 8: '1auh2Y5d9znvKp3onpG-PYCoj5auvabjMGENvfuK-lYA', 9: '1iLMBrMuH33i6NJ4XpEnweLqKZm6nihfSNmHs5jdmmV4', 10: '1x2kOhnBqMSd0yRxoMyu5GN55FW78AjDrPiu69RZUL4o'}
BDOCS={'m1': 'https://docs.google.com/document/d/1CwJSQ9nuCQp7mhXwWdgzUTbSVYjnxJAJums1ukountE/copy', 'x1_0': 'https://docs.google.com/document/d/1nVJUZk06_Qhy2qyu5EXYH_I2_z_UhB5SF9tWgNsdOXs/copy', 'x1_1': 'https://docs.google.com/document/d/1tkTXrbDi8HxzOogpnLMTqH4kIK8w7l0lwqqPuheIIxw/copy', 'x1_2': 'https://docs.google.com/document/d/1HQQ5trlLAtgCa1dPW1PdolbaCyDQ9pDFCk2XKwodHtQ/copy', 'm2': 'https://docs.google.com/document/d/1RvJq4dsZKbq85XvaNHJXcUqiLihEEzmyjFEEYZOfuhc/copy', 'x2_0': 'https://docs.google.com/document/d/1M-nyYKWb341-MYL1l3a5nK0HDHdU4h8g19RuYSydmwk/copy', 'x2_1': 'https://docs.google.com/document/d/19DmU47p8a5FdijR3yukEn86qsy3VpkmsjZVh1mlAm0k/copy', 'x2_2': 'https://docs.google.com/document/d/1jJv0TS_tA-ZkwTAeB621oWGxOexz56bGgg_Z0bHY2dw/copy', 'm3': 'https://docs.google.com/document/d/1N6Cz6-UshWtQt_25TGYyFwFnS6DJQP5c5wwVubUccrg/copy', 'x3_0': 'https://docs.google.com/document/d/12CGahEymjeh3gm424LVltFMHPyEI5Kgve_4CISdctqY/copy', 'x3_1': 'https://docs.google.com/document/d/1tXoL8J1vQoBxzuIg2pvpgT3kaain3wwAi3_RdCOqhhg/copy', 'x3_2': 'https://docs.google.com/document/d/1kq1gGcGFb8F7vDFH_pimAlgGN3iN-wffqPOgC1qy_SY/copy', 'm4': 'https://docs.google.com/document/d/1QKW4HeLeedt1L4LIY9Fahkc5kmrVEiRlmUQYzgykOfA/copy', 'x4_0': 'https://docs.google.com/document/d/1XuwVrGsKm__OA4zXRK_7aBabhyVtxxen6t5nsemOqZ4/copy', 'x4_1': 'https://docs.google.com/document/d/1Z-M-Ktov-0NcVGeeo-X2Omf-iVNrVIsNggQ-1XSKzAA/copy', 'x4_2': 'https://docs.google.com/document/d/1JSUCTQktUdW9z_Ez_4DJtpZVF4ZJ1aHlSIg9thmtFvc/copy', 'm5': 'https://docs.google.com/document/d/1c00v4A4o5Xhb4j4K82mbDpmxElLlwyMjncTibedK59g/copy', 'x5_0': 'https://docs.google.com/document/d/1y9biOIKZK9ZTxmkASf6MwHYQlei1s5n5UX6asRIyzLI/copy', 'x5_1': 'https://docs.google.com/document/d/1fu-UtmEsQn-2Q2I0kbD06gjX-2I9fIiNr1GjenD-BHg/copy', 'x5_2': 'https://docs.google.com/document/d/1CSKIAeTBUrd7EABtgwBmbN338qF6st-vc3CVSj75ZW8/copy', 'm6': 'https://docs.google.com/document/d/1ph5Pld5R0g-Bxjt3KPIfUX00ad0YCrJuc4yu1NsowNA/copy', 'x6_0': 'https://docs.google.com/document/d/10CZ88W7sQhndbUwbJSpBp1F-6xvnb8FCTdIbPqu1Psc/copy', 'x6_1': 'https://docs.google.com/document/d/1vbDG7UXagDWAaCkDJ8lKNX6FQVgZZqzq-K-Bj1PW93g/copy', 'x6_2': 'https://docs.google.com/document/d/1KxvikuQRDro-EhjjLfCty7icql8UjrP4k3EVBdrZGfE/copy', 'm7': 'https://docs.google.com/document/d/1ed9JtsTULGgKklsnTOg7dsVX_PNnEWKw_VShl3qbcK0/copy', 'x7_0': 'https://docs.google.com/document/d/14Fwf1gBotAsX2WQsiXpVZkTVp0OGOsVeivWSEy61Gq0/copy', 'x7_1': 'https://docs.google.com/document/d/1RSzyjtBeuROBCtyOVqs-B_UCIWtzEB6XsUYnC5SLFEg/copy', 'x7_2': 'https://docs.google.com/document/d/1cqJPPJ8-2eSoP6IX7MXdIMaaZKA0kYDVuxucKAVElxI/copy', 'm8': 'https://docs.google.com/document/d/1JzrsBAcfD0_g2bhVajbo-C1rFwtWpIeE3JE8C7uH9dQ/copy', 'x8_0': 'https://docs.google.com/document/d/13ZKOSev-xcTNqQoOIiotIr19hRZKwCSWMFK2KM2jiFM/copy', 'x8_1': 'https://docs.google.com/document/d/11x3X4apwTD6XDnsIX0B2zJjOwn4aroj7_ntS7IS2n1s/copy', 'x8_2': 'https://docs.google.com/document/d/1JI5jS3gZ7ApA1yyZOYVhJSTYn8r1-5wQP5RD8jG9DEc/copy', 'm9': 'https://docs.google.com/document/d/1fLQ9utLPJUYoKuzyCRZshA8-E6yqF5-wGoJJ0BKMLog/copy', 'x9_0': 'https://docs.google.com/document/d/1IXRo5jGeHJNkzvTRgn_VmzrX7cpU6OZzIeVsxj_NWZo/copy', 'x9_1': 'https://docs.google.com/document/d/1gZsMfus3HfQ5oEcKM1zSSODqH11NIFam-i8qGLz-2a0/copy', 'x9_2': 'https://docs.google.com/document/d/1eqW1hd8DU4W7is5S_vCJJYyfyZwyVE3f_VtLVB7eU2A/copy', 'm10': 'https://docs.google.com/document/d/1O3IIs-5-wAce0U51oBQsB9vG4yDK2sTdYNGxYN6nVIM/copy', 'x10_0': 'https://docs.google.com/document/d/1Syu9u1uiW7xglZiAsrGyEabp1K_RM_5EgcxpET78HR8/copy', 'x10_1': 'https://docs.google.com/document/d/1z0Db_XN1JszqEE6hshDWqQI6MO0xcvAjcyb3rMXDhyI/copy', 'x10_2': 'https://docs.google.com/document/d/11yqkeWXh_bltQvEhnWjU0sCK1VOPhg1moVqA0KSqG8A/copy'}

# Longer Dig deeper paragraphs
from more_long import M as _M
for _n,_m in _M.items(): R[_n]=(_m,)+tuple(R[_n][1:])

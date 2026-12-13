# Etap 5: klastry sieci Kohonena

Plik generuje `src/etap5_kohonen.py`, nie edytować ręcznie. Analiza: `analiza.md`.

- Rzeczowników: 1000, czasowników (składowych wektora): 100
- Neuronów liniowych: 50, epok: 10000, kroków uczenia: 10000000, ziarno: 2026
- Współczynnik uczenia: od 0.1 do 0.001
- Średni sygnał zwycięzcy (podobieństwo rzeczownika do wag): przed uczeniem 0.208, po uczeniu 0.829
- Neurony, które ani razu nie wygrały (wagi bez zmian od losowania): 0
- Neurony bez rzeczownika po uczeniu: 0
- Neurony z rzeczownikami: 50

Dla każdego neuronu: czasowniki o największej wadze i rzeczowniki, dla których jest zwycięzcą (od największego sygnału).

## Neuron #27: 183 rzeczowników (wygrane w uczeniu: 1835634)

Czasowniki: fare (1.00), avere (0.04), dare (0.02), trovare (0.02), cominciare (0.01), mandare (0.01)

Rzeczowniki: dio, bene, stanza, tavola, vista, volto, personaggio, incontro, santo, colpo, festa, spettacolo, confidenza, inchino, ricerca, miglio, cammino, cerimonia, professione, saluto, dispetto, untore, dimostrazione, ufizio, fare, istanza, congettura, fracasso, mistero, tiro, chiasso, menzione, mucchio, premura, sforzo, azione, impressione, interrogazione, preda, umore, barca, bellezza, congratulazione, contrasto, mascalzone, operazione, riverenza, scena, ala, bergamasco, carezza, classe, parer, patto, ragionamento, richiesta, sfogo, signoria, ufiziale, guasto, mulo, orazione, protesta, sacrifizio, scoperta, senato, sottosopra, buco, fermata, intimazione, penitenza, poeta, resistenza, scorta, asino, diavoleria, dolcezza, proposizione, stampa, tragitto, usco, capitale, chiamata, corbelleria, disordine, muso, pazzie, peccato, polenta, politico, testimonianza, accoglienze, baccano, brindisi, capolino, caro, comparsa, complimenti, deposizione, fantasma, guazzabuglio, ignorante, missione, quarantina, risa, scappata, scherzo, sparger, anticamera, contrapposto, domanda, cenno, matrimonio, dovere, giustizia, coraggio, guerra, proposta, effetto, figura, conto, legge, atto, relazione, guardia, largo, torto, vendetta, salto, voto, male, disegno, rumore, piacere, visita, scusa, diavolo, accoglienza, uso, discorso, fascio, compagnia, complimento, difficoltà, angheria, fagotto, gioco, noce, carità, passo, servizio, vita, onore, scelta, grazia, miracolo, salita, compassione, mestiere, promessa, viso, amicizia, memoria, sera, scrittore, esclamazione, bravo, monaca, ribrezzo, paragone, brigata, attenzione, vestito, delitto, caso, cosa, giorno, terrore, folla, soldato, viaggio, voce, fortuna

## Neuron #35: 129 rzeczowników (wygrane w uczeniu: 1285973)

Czasowniki: avere (0.99), dare (0.09), fare (0.08), mettere (0.05), passare (0.04), trovare (0.03)

Rzeczowniki: bisogno, governatore, motivo, presenza, disgrazia, innominare, cavaliere, fantasia, sonno, scienza, governo, luna, minuto, pianta, ragion, apparenza, colloquio, pelle, pochino, timor, tetto, grata, incomodo, rischio, testimone, abilità, gola, inferno, ispirazione, spirito, discrezione, esercizio, politica, sommissione, veduta, vocazione, straordinario, valore, argento, done, granaglie, intoppo, susurro, accesso, assunto, convente, fior, scapestrato, temerità, avviamento, idea, voglia, intenzione, fretta, paura, colpa, gusto, giudizio, forza, mezzo, virtù, gente, birro, fede, destrezza, indizio, dolore, conoscenza, parente, aria, amico, malizia, riguardo, prudenza, cencio, ragione, moglie, pace, sangue, casa, modo, cuore, tempo, speranza, sentenza, opera, senso, peste, volontà, consolazione, debito, pazienza, affare, diritto, parte, raccolta, facoltà, specie, cattura, pezzetto, notizia, testa, vino, pratica, radice, anno, mese, poco, danario, protezione, figlio, poveretto, obbligo, chiave, segreto, certezza, bisaccia, minaccia, farina, figliuolo, nome, pensiero, vantaggio, soggetto, passaggio, fine, persona, decoro, spalla

## Neuron #43: 80 rzeczowników (wygrane w uczeniu: 795147)

Czasowniki: vedere (0.99), fare (0.13), avere (0.07), lasciare (0.06), prendere (0.03), aspettare (0.02)

Rzeczowniki: miseria, moltitudine, prete, piano, fanciullo, galantuomine, natura, sole, lago, interesse, albero, bussola, piazzetta, montagna, aspettativa, benefattore, pietra, portamento, solitudine, vescovo, apertura, predicatore, portico, striscia, barlume, probabilità, pulpito, scompiglio, chiarore, desolazione, muraglia, offeso, sapienza, aumento, infermeria, livido, parata, ora, uomo, letto, medico, novità, cardinale, cassa, padre, monte, innominato, insegna, forestiero, spiraglio, progetto, tentativo, contrario, deserto, riflessione, carrozza, faccia, acqua, monastero, nemico, causa, mamma, cappuccino, capanna, recinto, luce, schiera, carne, iniquità, perversità, volta, cugino, figlia, posto, movimento, momento, poverino, immaginazione, campo, pericolo

## Neuron #18: 62 rzeczowników (wygrane w uczeniu: 621184)

Czasowniki: dare (0.99), fare (0.08), avere (0.05), vedere (0.04), aggiungere (0.03), portare (0.02)

Rzeczowniki: occhiata, tenerezza, inquietudine, sacco, retta, benedizione, fastidio, vigore, assalto, maestro, parero, spinta, eminenza, ragguaglio, udienza, avvertimento, bastonata, disinvoltura, veste, collana, decisione, gelosia, picchio, calcio, sospetto, parere, noia, istruzione, ordine, opportunità, titolo, occasione, segno, esempio, ricordo, carattere, prova, ombra, fuoco, aiuto, carico, cagione, commissione, punto, biglietto, consenso, orecchio, pesta, santità, scossa, amore, principio, saggio, spiegazione, errore, luogo, consiglio, lode, cognome, aspetto, sentimento, libro

## Neuron #20: 49 rzeczowników (wygrane w uczeniu: 491890)

Czasowniki: prendere (0.98), avere (0.12), posare (0.08), fare (0.05), levare (0.04), riprendere (0.03)

Rzeczowniki: terra, partito, duomo, libertà, diritta, linguaggio, misura, divertimento, sporta, descrizione, paniera, rincorsa, staffa, candela, morso, porzione, scesa, vizio, impegno, concerto, incarico, cura, risoluzione, compagno, cappello, mira, riputazione, informazione, fagottino, carta, schioppo, calamaio, bordone, lume, strada, tono, strumento, precauzione, bacio, fuga, breviario, creatura, ardire, pezzo, famiglia, scodella, pretesto, podestà, ospite

## Neuron #17: 38 rzeczowników (wygrane w uczeniu: 380664)

Czasowniki: mettere (0.99), fare (0.09), stendere (0.05), levare (0.03), mandare (0.03), girare (0.02)

Rzeczowniki: mente, destra, osteria, studio, sposo, abbondanza, sospiro, appetito, benevolenza, ardore, generale, cintura, coltellaccio, scelleratezza, corredo, pugnale, grembiule, arnese, dito, piede, autore, mano, respiro, galantuomo, particolare, diligenza, membra, assedio, soffio, punta, costernazione, unghia, veleno, città, regola, velo, grano, mondo

## Neuron #10: 31 rzeczowników (wygrane w uczeniu: 311089)

Czasowniki: dire (0.98), fare (0.16), vedere (0.13), gridare (0.03), mandare (0.03), mettere (0.03)

Rzeczowniki: parolina, lettore, silenzio, forno, vero, corte, principino, galera, bugia, fiamma, divozione, montanaro, no, verità, oste, sproposito, re, spesa, monatto, monsignore, confusione, bestione, parola, vossignoria, vecchia, scalino, morto, preghiera, signore, cervello, conte

## Neuron #48: 29 rzeczowników (wygrane w uczeniu: 291070)

Czasowniki: trovare (0.99), mettere (0.09), chiedere (0.07), cercare (0.03), rendere (0.03), provare (0.03)

Rzeczowniki: tribunale, scala, verso, lingua, baroccio, dottrina, occupazione, ribaldo, cavalcatura, comune, porcheria, scaletta, dispiacero, esordio, attrattiva, bandolo, cascina, ripiego, rimedio, asilo, alloggio, testimonio, refrigerio, villaggio, buca, ostacolo, corona, grido, ricovero

## Neuron #24: 28 rzeczowników (wygrane w uczeniu: 279315)

Czasowniki: portare (0.97), vedere (0.16), avere (0.10), fare (0.07), prendere (0.06), conoscere (0.05)

Rzeczowniki: lavoro, quantità, ciuffo, taglio, cambiamento, convenienza, asta, busto, pena, abito, capello, resto, roba, rispetto, fiasco, conseguenza, campanello, danno, soccorso, livrea, piatto, via, arma, frutto, croce, spada, nuovo, arte

## Neuron #33: 27 rzeczowników (wygrane w uczeniu: 268953)

Czasowniki: sentire (0.99), fare (0.08), trovare (0.07), avere (0.06), cessare (0.03), battere (0.03)

Rzeczowniki: povero, vergogna, rabbia, fame, rimorso, inclinazione, sciagura, scherno, suggezione, predico, indegnazione, rumor, imprecazione, pro, anima, pietà, sicurezza, smania, bisbiglio, tocco, peso, ripugnanza, osso, dispiacere, orrore, affezione, forma

## Neuron #14: 23 rzeczowników (wygrane w uczeniu: 228763)

Czasowniki: tenere (0.98), fare (0.12), avere (0.08), mettere (0.07), prendere (0.06), portare (0.05)

Rzeczowniki: grida, orlo, giudice, lanzichenecco, potenza, supplica, flagello, spettatore, capitolo, penna, ragazzo, spia, bambino, lacrima, soldo, quattrino, martello, corrispondenza, viaggiatore, battente, elemosina, bastone, spavento

## Neuron #15: 20 rzeczowników (wygrane w uczeniu: 199914)

Czasowniki: provare (0.85), sapere (0.51), avere (0.07), nascondere (0.05), cessare (0.05), lasciare (0.05)

Rzeczowniki: curiosità, invidia, contentezza, misto, rigore, impulso, astio, desiderio, gioia, conforto, turbamento, carestia, allegrezza, ira, chiacchiera, presentimento, taglia, adoprar, briga, cielo

## Neuron #47: 18 rzeczowników (wygrane w uczeniu: 181008)

Czasowniki: lasciare (0.76), cercare (0.63), finire (0.07), attaccare (0.06), stringere (0.06), trovare (0.04)

Rzeczowniki: sostanza, angolo, fila, traccia, saccheggio, ossa, desidèri, bianco, foglia, sentiero, impiego, colei, paniere, alleato, manico, maniera, pistola, frase

## Neuron #16: 15 rzeczowników (wygrane w uczeniu: 150003)

Czasowniki: alzare (0.77), rendere (0.62), fissare (0.08), girare (0.05), rinascere (0.04), portare (0.04)

Rzeczowniki: bicchiere, sinistra, barba, colonna, zampa, calcagno, tanto, opinione, merito, esecuzione, compagna, abbandono, contraccambio, occhio, sguardo

## Neuron #23: 15 rzeczowników (wygrane w uczeniu: 150061)

Czasowniki: passare (0.94), vedere (0.30), lasciare (0.07), accennare (0.06), voltare (0.06), finire (0.06)

Rzeczowniki: processione, odio, comitiva, garzone, cancello, dugento, immagine, ponte, stecconato, macchia, porta, canto, burrasca, carro, muro

## Neuron #1: 13 rzeczowników (wygrane w uczeniu: 129987)

Czasowniki: toccare (0.74), scrivere (0.66), conoscere (0.08), passare (0.06), ricevere (0.03), mandare (0.03)

Rzeczowniki: fondo, paglia, tasto, schioppettata, incidentemente, trattato, dispaccio, esortazione, parolaccia, condoglianza, soglia, petto, lettera

## Neuron #28: 13 rzeczowników (wygrane w uczeniu: 130020)

Czasowniki: aprire (0.74), mandare (0.51), chiudere (0.41), spalancare (0.16), spingere (0.07), cercare (0.03)

Rzeczowniki: adito, finestra, lazzeretto, stradetta, bocca, uscio, sportello, lettiga, sfida, incettatore, offerta, cortiletto, armadio

## Neuron #49: 13 rzeczowników (wygrane w uczeniu: 129997)

Czasowniki: chiamare (0.96), vedere (0.10), riprendere (0.09), lasciare (0.09), portare (0.09), tirare (0.09)

Rzeczowniki: impiccio, guardiano, console, sagrestano, cappellano, cavallo, corpo, tariffa, conversa, curato, giovine, frata, donna

## Neuron #4: 12 rzeczowników (wygrane w uczeniu: 120198)

Czasowniki: raccontare (0.90), conoscere (0.43), ringraziare (0.08), riferire (0.08), fare (0.02), avere (0.02)

Rzeczowniki: avventura, storia, giornata, borgo, costrutto, abboccamento, accaduto, accidente, avvenimento, circostanza, debolezza, arme

## Neuron #9: 12 rzeczowników (wygrane w uczeniu: 119984)

Czasowniki: ricevere (0.94), dare (0.22), ottenere (0.21), avere (0.13), trovare (0.06), aspettare (0.05)

Rzeczowniki: gentiluomo, sollievo, danaro, premio, grandine, alimento, addio, avviso, risposta, operaio, soddisfazione, intento

## Neuron #34: 12 rzeczowników (wygrane w uczeniu: 119581)

Czasowniki: mostrare (0.57), ripetere (0.57), dimenticare (0.53), raccogliere (0.16), cessare (0.11), cercare (0.05)

Rzeczowniki: disprezzo, sdegno, esperienza, esame, canzone, formola, gravità, proponimento, meglio, guaio, maraviglia, timore

## Neuron #42: 12 rzeczowników (wygrane w uczeniu: 119892)

Czasowniki: riprendere (0.86), fare (0.29), continuare (0.27), avere (0.16), perdere (0.11), finire (0.09)

Rzeczowniki: espressione, frato, corso, fiato, principe, vecchio, notaio, mercante, filo, animo, madre, racconto

## Neuron #3: 11 rzeczowników (wygrane w uczeniu: 109940)

Czasowniki: visitare (0.96), vedere (0.22), portare (0.13), costeggiare (0.06), girare (0.03), trovare (0.03)

Rzeczowniki: palazzo, panca, ammalato, villa, parrocchia, entratura, chiesa, infermo, conversazione, cadavere, assito

## Neuron #2: 10 rzeczowników (wygrane w uczeniu: 99987)

Czasowniki: mantenere (0.95), fissare (0.26), mandare (0.09), attraversare (0.09), avere (0.07), accrescere (0.07)

Rzeczowniki: dotto, pompa, pestilenza, editto, migliaio, esercito, piazza, credito, prezzo, meta

## Neuron #25: 10 rzeczowników (wygrane w uczeniu: 99904)

Czasowniki: levare (0.82), studiare (0.46), cercare (0.22), rimettere (0.17), cominciare (0.12), cessare (0.10)

Rzeczowniki: fiore, mattone, ordigno, notte, bestia, dubbio, contegno, fandonia, apparizione, stomaco

## Neuron #13: 9 rzeczowników (wygrane w uczeniu: 90015)

Czasowniki: guardare (0.95), vedere (0.19), trovare (0.15), chiudere (0.09), tenere (0.09), avere (0.09)

Rzeczowniki: guida, biancheria, conquistatore, cane, bubbone, bottega, padrone, valle, paese

## Neuron #19: 9 rzeczowników (wygrane w uczeniu: 90000)

Czasowniki: attraversare (0.90), pendere (0.33), spingere (0.28), avere (0.07), girare (0.07), prendere (0.00)

Rzeczowniki: sala, spazio, orto, bosco, calca, cortile, ritratto, generazione, vittima

## Neuron #46: 9 rzeczowników (wygrane w uczeniu: 89964)

Czasowniki: indicare (0.64), esprimere (0.50), sostenere (0.41), crescere (0.35), nascondere (0.15), conoscere (0.15)

Rzeczowniki: impazienza, numero, cupola, stato, comando, agitazione, affetto, tormento, fiducia

## Neuron #26: 8 rzeczowników (wygrane w uczeniu: 80009)

Czasowniki: pregare (0.73), descrivere (0.59), ringraziare (0.34), sapere (0.00), continuare (0.00), guardare (0.00)

Rzeczowniki: sarto, vicino, inginocchione, meschino, abitudine, attività, costanza, barcaiolo

## Neuron #37: 8 rzeczowników (wygrane w uczeniu: 79976)

Czasowniki: riconoscere (0.97), dire (0.11), portare (0.11), vedere (0.11), chiamare (0.09), fare (0.09)

Rzeczowniki: convento, avanzo, filatoio, prigione, contagio, macchina, servitore, superiorità

## Neuron #11: 7 rzeczowników (wygrane w uczeniu: 69994)

Czasowniki: tirare (0.98), mettere (0.19), trovare (0.08), avere (0.08), vedere (0.00), dare (0.00)

Rzeczowniki: collo, genere, vento, paletto, catenaccio, farsetto, pano

## Neuron #29: 7 rzeczowników (wygrane w uczeniu: 70007)

Czasowniki: usare (0.85), riferire (0.48), abbassare (0.14), avere (0.13), raccogliere (0.07), dare (0.07)

Rzeczowniki: violenza, cittadino, artifizio, misericordia, tratto, venerazione, baldanza

## Neuron #30: 7 rzeczowników (wygrane w uczeniu: 69997)

Czasowniki: formare (0.99), avere (0.09), accrescere (0.09), fare (0.00), mettere (0.00), prendere (0.00)

Rzeczowniki: crocchio, lega, massa, processo, proverbio, catena, concetto

## Neuron #22: 6 rzeczowników (wygrane w uczeniu: 59985)

Czasowniki: aggiungere (0.87), perdere (0.37), stringere (0.25), abbassare (0.11), finire (0.11), avere (0.11)

Rzeczowniki: angustia, disgraziato, temporale, autorità, amaro, labbro

## Neuron #36: 6 rzeczowników (wygrane w uczeniu: 59995)

Czasowniki: guastare (0.94), proferire (0.23), usare (0.16), sapere (0.14), raccontare (0.11), dire (0.07)

Rzeczowniki: faccenda, negozio, benefizio, compiacenza, fatto, vocabolo

## Neuron #45: 6 rzeczowników (wygrane w uczeniu: 59992)

Czasowniki: mangiare (0.70), chinare (0.61), abbassare (0.20), mettere (0.13), portare (0.12), vedere (0.11)

Rzeczowniki: boccone, ultimo, pane, passeggiero, fronte, capo

## Neuron #8: 5 rzeczowników (wygrane w uczeniu: 49978)

Czasowniki: buttare (0.87), tirare (0.25), prendere (0.24), avere (0.22), lasciare (0.13), levare (0.12)

Rzeczowniki: serratura, ciottolo, briglia, gamba, impresa

## Neuron #21: 5 rzeczowników (wygrane w uczeniu: 49998)

Czasowniki: battere (0.77), accennare (0.59), chiudere (0.10), toccare (0.10), cavare (0.10), mostrare (0.10)

Rzeczowniki: palma, pugno, dente, lato, messo

## Neuron #32: 5 rzeczowników (wygrane w uczeniu: 49999)

Czasowniki: godere (0.67), intendere (0.67), pensare (0.33), tenere (0.00), posare (0.00), crescere (0.00)

Rzeczowniki: fama, comodo, necessità, latino, provvidenza

## Neuron #38: 5 rzeczowników (wygrane w uczeniu: 49999)

Czasowniki: costeggiare (0.85), aiutare (0.48), accompagnare (0.20), fare (0.00), alzare (0.00), passare (0.00)

Rzeczowniki: fianco, confine, canale, duca, gesto

## Neuron #39: 5 rzeczowników (wygrane w uczeniu: 50080)

Czasowniki: gettare (0.97), rendere (0.16), sapere (0.11), prendere (0.11), raccogliere (0.11), crescere (0.00)

Rzeczowniki: lor, cappone, rada, risparmio, panno

## Neuron #41: 5 rzeczowników (wygrane w uczeniu: 50000)

Czasowniki: coprire (0.88), cacciare (0.43), conoscere (0.18), mandare (0.06), dire (0.00), prendere (0.00)

Rzeczowniki: mento, metà, pavimento, mancamento, urlo

## Neuron #5: 4 rzeczowników (wygrane w uczeniu: 39994)

Czasowniki: chiedere (0.91), aspettare (0.34), cercare (0.24), sapere (0.00), passare (0.00), accennare (0.00)

Rzeczowniki: licenza, riposo, poppa, ritorno

## Neuron #0: 3 rzeczowników (wygrane w uczeniu: 29969)

Czasowniki: scoprire (0.86), avere (0.51), lasciare (0.00), gettare (0.00), spingere (0.00), usare (0.00)

Rzeczowniki: birbone, casetta, campanile

## Neuron #6: 3 rzeczowników (wygrane w uczeniu: 29984)

Czasowniki: annunziare (0.81), domandare (0.48), attaccare (0.34), studiare (0.00), pregare (0.00), fissare (0.00)

Rzeczowniki: squadra, vicario, pianto

## Neuron #7: 3 rzeczowników (wygrane w uczeniu: 29958)

Czasowniki: accrescere (0.86), dare (0.51), cavare (0.00), conoscere (0.00), visitare (0.00), tenere (0.00)

Rzeczowniki: passione, disposizione, persuasione

## Neuron #31: 3 rzeczowników (wygrane w uczeniu: 29994)

Czasowniki: cavare (0.94), avere (0.19), tirare (0.19), dare (0.19), esprimere (0.00), posare (0.00)

Rzeczowniki: argomento, nastro, berlinga

## Neuron #40: 3 rzeczowników (wygrane w uczeniu: 29966)

Czasowniki: accettare (0.84), avere (0.46), mettere (0.19), dare (0.19), levare (0.00), prendere (0.00)

Rzeczowniki: ricompensa, condizione, scudo

## Neuron #44: 3 rzeczowników (wygrane w uczeniu: 29989)

Czasowniki: ritirare (0.93), stendere (0.29), dare (0.07), mettere (0.07), alzare (0.07), cercare (0.07)

Rzeczowniki: adagio, strascico, braccio

## Neuron #12: 1 rzeczowników (wygrane w uczeniu: 10000)

Czasowniki: richiedere (1.00), tenere (0.00), attraversare (0.00), dare (0.00), lasciare (0.00), spalancare (0.00)

Rzeczowniki: carica

## Neurony bez rzeczowników

brak

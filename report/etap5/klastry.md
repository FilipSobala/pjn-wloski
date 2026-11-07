# Etap 5: klastry sieci Kohonena

Plik generuje `src/etap5_kohonen.py`, nie edytować ręcznie. Analiza: `analiza.md`.

- Rzeczowników: 1000, czasowników (składowych wektora): 100
- Neuronów liniowych: 50, epok: 10000, kroków uczenia: 10000000, ziarno: 2026
- Współczynnik uczenia: od 0.1 do 0.001
- Średni sygnał zwycięzcy (podobieństwo rzeczownika do wag): przed uczeniem 0.209, po uczeniu 0.831
- Neurony, które ani razu nie wygrały (wagi bez zmian od losowania): 0
- Neurony bez rzeczownika po uczeniu: 0
- Neurony z rzeczownikami: 50

Dla każdego neuronu: czasowniki o największej wadze i rzeczowniki, dla których jest zwycięzcą (od największego sygnału).

## Neuron #27: 185 rzeczowników (wygrane w uczeniu: 1857418)

Czasowniki: fare (1.00), avere (0.04), dare (0.02), sentire (0.02), cominciare (0.01), vedere (0.01)

Rzeczowniki: dio, bene, stanza, tavola, vista, volto, personaggio, poeta, santo, spettacolo, incontro, colpo, festa, confidenza, inchino, ricerca, miglio, cammino, cerimonia, professione, saluto, dispetto, untore, dimostrazione, istanza, ufizio, fare, chiasso, congettura, fracasso, impressione, mistero, premura, sforzo, tiro, azione, menzione, mucchio, scena, interrogazione, parer, ala, bellezza, carezza, preda, umore, barca, classe, congratulazione, contrasto, mascalzone, operazione, bergamasco, patto, protesta, ragionamento, richiesta, scoperta, scorta, senato, sfogo, signoria, ufiziale, guasto, mulo, orazione, sacrifizio, sottosopra, stampa, buco, dolcezza, dono, fermata, intimazione, penitenza, proposizione, resistenza, asino, diavoleria, messa, politico, testimonianza, tragitto, usco, capitale, caro, chiamata, copia, corbelleria, disordine, ignorante, muso, noviziato, pazzie, peccato, polenta, accoglienze, baccano, brindisi, capolino, comparsa, complimenti, deposizione, fantasma, guazzabuglio, missione, pettegolezzo, quarantina, risa, scappata, scherzo, domanda, cenno, matrimonio, dovere, giustizia, riverenza, guerra, coraggio, proposta, effetto, legge, atto, relazione, guardia, conto, largo, torto, vendetta, figura, salto, voto, male, disegno, piacere, scusa, compagnia, diavolo, rumore, accoglienza, uso, passo, discorso, complimento, difficoltà, fascio, angheria, gioco, fagotto, noce, carità, servizio, vita, visita, scelta, grazia, miracolo, salita, compassione, amicizia, mestiere, onore, promessa, viso, memoria, pietà, esclamazione, bravo, danno, monaca, paragone, attenzione, vestito, brigata, delitto, caso, giorno, cosa, terrore, libro, dispiacere, soldato, servitore, viaggio, voce

## Neuron #24: 136 rzeczowników (wygrane w uczeniu: 1370541)

Czasowniki: avere (0.99), fare (0.07), dare (0.06), mettere (0.05), passare (0.03), perdere (0.03)

Rzeczowniki: governatore, motivo, presenza, cavaliere, disgrazia, fantasia, innominare, scienza, sonno, governo, luna, erta, apparenza, minuto, pianta, ragion, spirito, colloquio, pelle, pochino, timor, incomodo, testimone, tetto, abilità, grata, inferno, ispirazione, rischio, capriccio, esercizio, gola, discrezione, politica, sommissione, valore, veduta, vocazione, straordinario, argento, done, granaglie, intoppo, susurro, vena, accesso, assunto, convente, fior, nota, pancia, scapestrato, bisogno, idea, fretta, voglia, intenzione, fede, gusto, paura, colpa, giudizio, virtù, forza, mezzo, birro, gente, destrezza, speranza, dolore, conoscenza, parente, malizia, riguardo, prudenza, cencio, moglie, cuore, amico, pace, sangue, opera, ragione, tempo, senso, peste, sentenza, volontà, aria, debito, immaginazione, affezione, indizio, consolazione, pazienza, affare, notizia, diritto, modo, parte, testa, specie, cattura, pezzetto, vino, pratica, radice, gamba, anno, mese, figlio, protezione, nome, danario, poveretto, poco, chiave, obbligo, certezza, birbone, casetta, venerazione, segreto, bisaccia, farina, preferenza, ricompensa, figliuolo, casa, pensiero, fine, concetto, dubbio, autorità, decoro, spalla

## Neuron #43: 86 rzeczowników (wygrane w uczeniu: 858783)

Czasowniki: vedere (0.99), fare (0.13), avere (0.05), lasciare (0.03), visitare (0.03), aspettare (0.02)

Rzeczowniki: moltitudine, piano, miseria, fanciullo, natura, lago, interesse, sole, galantuomine, albero, bussola, piazzetta, montagna, aspettativa, benefattore, pietra, portamento, solitudine, vescovo, apertura, predicatore, portico, raggio, striscia, barlume, chiarore, desolazione, probabilità, pulpito, sapienza, scompiglio, muraglia, offeso, parata, aumento, infermeria, livido, ora, letto, uomo, prete, novità, cardinale, cassa, medico, padre, innominato, monte, insegna, forestiero, spiraglio, tentativo, progetto, contrario, deserto, riflessione, faccia, acqua, nemico, causa, mamma, chiesa, conversazione, infermo, carrozza, cappuccino, bubbone, recinto, cresta, schiera, carne, macchina, catena, iniquità, perversità, volta, cugino, figlia, movimento, momento, monastero, capanna, giovine, fronte, maraviglia, pericolo

## Neuron #39: 64 rzeczowników (wygrane w uczeniu: 632377)

Czasowniki: dare (0.99), avere (0.13), fare (0.07), aggiungere (0.03), lasciare (0.03), vedere (0.03)

Rzeczowniki: sospetto, parere, occhiata, tenerezza, inquietudine, sacco, retta, maestro, benedizione, fastidio, vigore, assalto, parero, ragguaglio, spinta, eminenza, udienza, avvertimento, bastonata, disinvoltura, veste, collana, decisione, gelosia, picchio, ordine, noia, istruzione, titolo, opportunità, carattere, occasione, segno, ricordo, esempio, prova, ombra, aiuto, fuoco, carico, raccolta, facoltà, commissione, cagione, punto, biglietto, passione, orecchio, principio, amore, consenso, saggio, errore, spiegazione, santità, luogo, soggetto, consiglio, disposizione, vantaggio, berlinga, passaggio, lode, scudo

## Neuron #16: 51 rzeczowników (wygrane w uczeniu: 507407)

Czasowniki: prendere (0.98), avere (0.13), posare (0.08), lasciare (0.06), fare (0.06), vedere (0.05)

Rzeczowniki: terra, impegno, partito, libertà, duomo, diritta, linguaggio, misura, divertimento, sporta, descrizione, paniera, rincorsa, staffa, candela, morso, porzione, scesa, concerto, incarico, cura, risoluzione, compagno, cappello, riputazione, informazione, mira, fagottino, lume, carta, schioppo, calamaio, bordone, strada, tono, strumento, fuga, breviario, creatura, posto, ardire, pezzo, poverino, famiglia, pretesto, scodella, aspetto, podestà, briglia, panno, impresa

## Neuron #20: 36 rzeczowników (wygrane w uczeniu: 361619)

Czasowniki: mettere (0.99), fare (0.10), stendere (0.05), abbassare (0.03), dare (0.02), voltare (0.02)

Rzeczowniki: mente, destra, osteria, studio, sposo, abbondanza, sospiro, generale, appetito, ardore, cintura, coltellaccio, scelleratezza, corredo, pugnale, eloquenza, grembiule, dito, piede, mano, autore, galantuomo, particolare, diligenza, membra, punta, farsetto, benevolenza, costernazione, veleno, soffio, unghia, regola, grano, velo, capo

## Neuron #38: 35 rzeczowników (wygrane w uczeniu: 346514)

Czasowniki: dire (0.98), fare (0.14), vedere (0.11), gridare (0.06), riconoscere (0.03), mandare (0.03)

Rzeczowniki: parolina, lettore, vero, forno, questione, corte, principino, galera, fiamma, bugia, divozione, montanaro, no, critico, verità, oste, sproposito, re, spesa, monatto, monsignore, confusione, bestione, parola, vossignoria, silenzio, prigione, vecchia, pesta, scalino, morto, preghiera, signore, cervello, conte

## Neuron #46: 30 rzeczowników (wygrane w uczeniu: 300135)

Czasowniki: portare (0.97), vedere (0.15), avere (0.10), prendere (0.08), visitare (0.05), mettere (0.05)

Rzeczowniki: lavoro, quantità, ciuffo, taglio, cambiamento, asta, convenienza, abito, pena, capello, resto, roba, rispetto, fiasco, conseguenza, campanello, vizio, soccorso, piatto, frutto, via, livrea, corpo, contagio, arma, croce, cadavere, spada, assito, nuovo

## Neuron #48: 29 rzeczowników (wygrane w uczeniu: 286761)

Czasowniki: trovare (0.98), fare (0.11), mettere (0.09), chiedere (0.07), avere (0.05), rendere (0.03)

Rzeczowniki: tribunale, scala, lingua, baroccio, occupazione, ribaldo, cavalcatura, comune, porcheria, precetto, scaletta, dispiacero, esordio, ripiego, rimedio, sera, scrittore, asilo, alloggio, verso, testimonio, dottrina, refrigerio, folla, grido, corona, persona, villaggio, pano

## Neuron #33: 25 rzeczowników (wygrane w uczeniu: 250102)

Czasowniki: sentire (0.99), trovare (0.08), avere (0.05), lasciare (0.03), battere (0.03), levare (0.03)

Rzeczowniki: povero, vergogna, rabbia, fame, dignità, rimorso, inclinazione, sciagura, scherno, suggezione, predico, rumor, indegnazione, pro, imprecazione, anima, sicurezza, smania, osso, tocco, peso, bisbiglio, scossa, orrore, superiorità

## Neuron #26: 23 rzeczowników (wygrane w uczeniu: 229129)

Czasowniki: tenere (0.98), fare (0.12), avere (0.08), mettere (0.07), prendere (0.06), portare (0.05)

Rzeczowniki: grida, orlo, giudice, lanzichenecco, potenza, supplica, flagello, spettatore, capitolo, penna, ragazzo, spia, bambino, lacrima, soldo, quattrino, martello, corrispondenza, battente, viaggiatore, elemosina, bastone, spavento

## Neuron #25: 17 rzeczowników (wygrane w uczeniu: 170036)

Czasowniki: provare (0.97), fare (0.10), sapere (0.10), avere (0.09), esprimere (0.09), sentire (0.08)

Rzeczowniki: invidia, contentezza, misto, rigore, impulso, gioia, conforto, ribrezzo, curiosità, ira, ripugnanza, turbamento, allegrezza, carestia, desiderio, sentimento, fortuna

## Neuron #11: 16 rzeczowników (wygrane w uczeniu: 160047)

Czasowniki: lasciare (0.78), chiamare (0.61), girare (0.06), cessare (0.06), mandare (0.03), fermare (0.03)

Rzeczowniki: cavallo, sostanza, angolo, fila, traccia, ossa, saccheggio, bianco, desidèri, impiccio, guardiano, console, sagrestano, frata, tariffa, curato

## Neuron #17: 15 rzeczowników (wygrane w uczeniu: 150143)

Czasowniki: passare (0.95), vedere (0.28), lasciare (0.06), accennare (0.06), voltare (0.06), finire (0.06)

Rzeczowniki: ponte, odio, processione, comitiva, garzone, cancello, dugento, immagine, stecconato, macchia, canto, burrasca, porta, carro, muro

## Neuron #47: 14 rzeczowników (wygrane w uczeniu: 140012)

Czasowniki: alzare (0.84), formare (0.52), fissare (0.09), girare (0.05), rendere (0.04), portare (0.04)

Rzeczowniki: sinistra, tanto, barba, colonna, zampa, calcagno, bicchiere, occhio, sguardo, crocchio, lega, massa, processo, proverbio

## Neuron #19: 13 rzeczowników (wygrane w uczeniu: 130007)

Czasowniki: cercare (0.85), mostrare (0.36), chiedere (0.36), trovare (0.11), attaccare (0.09), scegliere (0.03)

Rzeczowniki: poppa, foglia, impiego, colei, paniere, ricovero, maniera, pistola, disprezzo, sdegno, esperienza, licenza, riposo

## Neuron #28: 12 rzeczowników (wygrane w uczeniu: 121056)

Czasowniki: scrivere (0.83), descrivere (0.46), sostenere (0.27), fare (0.09), girare (0.05), cercare (0.05)

Rzeczowniki: trattato, poemetto, elogio, esortazione, parolaccia, lettera, forma, abitudine, attività, costanza, affetto, tormento

## Neuron #29: 12 rzeczowników (wygrane w uczeniu: 119501)

Czasowniki: riprendere (0.88), domandare (0.21), fare (0.21), continuare (0.19), avere (0.17), perdere (0.11)

Rzeczowniki: frato, espressione, fiato, principe, cappellano, vecchio, notaio, filo, animo, madre, mercante, pianto

## Neuron #36: 12 rzeczowników (wygrane w uczeniu: 120052)

Czasowniki: raccontare (0.84), conoscere (0.53), riferire (0.08), ringraziare (0.08), girare (0.07), mettere (0.04)

Rzeczowniki: avventura, storia, giornata, borgo, costrutto, abboccamento, avvenimento, accidente, circostanza, debolezza, arme, mondo

## Neuron #3: 11 rzeczowników (wygrane w uczeniu: 110180)

Czasowniki: visitare (0.78), mantenere (0.61), stabilire (0.09), fare (0.00), crescere (0.00), domandare (0.00)

Rzeczowniki: palazzo, panca, villa, ammalato, parrocchia, entratura, pestilenza, pompa, dotto, migliaio, editto

## Neuron #18: 10 rzeczowników (wygrane w uczeniu: 99623)

Czasowniki: ricevere (0.96), dare (0.20), avere (0.15), prendere (0.08), trovare (0.07), aspettare (0.06)

Rzeczowniki: gentiluomo, sollievo, danaro, grandine, premio, addio, avviso, bacio, risposta, operaio

## Neuron #21: 10 rzeczowników (wygrane w uczeniu: 99987)

Czasowniki: guardare (0.81), chiudere (0.44), intendere (0.32), trovare (0.12), avere (0.11), tenere (0.11)

Rzeczowniki: valle, guida, biancheria, cane, bottega, padrone, cortiletto, armadio, necessità, latino

## Neuron #31: 10 rzeczowników (wygrane w uczeniu: 99808)

Czasowniki: attraversare (0.95), spingere (0.22), mettere (0.14), avere (0.11), mantenere (0.09), lasciare (0.05)

Rzeczowniki: sala, spazio, orto, bosco, cortile, calca, città, piazza, campo, vittima

## Neuron #42: 10 rzeczowników (wygrane w uczeniu: 98778)

Czasowniki: sapere (0.71), pregare (0.59), ringraziare (0.36), raccontare (0.08), dire (0.06), vedere (0.03)

Rzeczowniki: cielo, chiacchiera, presentimento, taglia, sarto, vicino, inginocchione, meschino, fatto, barcaiolo

## Neuron #10: 9 rzeczowników (wygrane w uczeniu: 90002)

Czasowniki: toccare (0.99), conoscere (0.09), dare (0.07), dire (0.07), passare (0.07), studiare (0.00)

Rzeczowniki: fondo, paglia, religione, tasto, schioppettata, incidentemente, soglia, petto, cognome

## Neuron #14: 9 rzeczowników (wygrane w uczeniu: 90002)

Czasowniki: rendere (0.84), gettare (0.54), fare (0.00), crescere (0.00), domandare (0.00), presentare (0.00)

Rzeczowniki: risparmio, opinione, merito, esecuzione, compagna, abbandono, lor, cappone, rada

## Neuron #7: 8 rzeczowników (wygrane w uczeniu: 80118)

Czasowniki: levare (0.92), mettere (0.28), cercare (0.24), trovare (0.09), vedere (0.09), fare (0.05)

Rzeczowniki: fiore, mattone, ordigno, respiro, assedio, notte, ostacolo, bestia

## Neuron #41: 8 rzeczowników (wygrane w uczeniu: 80007)

Czasowniki: tirare (0.86), costeggiare (0.51), fare (0.00), crescere (0.00), domandare (0.00), presentare (0.00)

Rzeczowniki: collo, genere, vento, paletto, catenaccio, fianco, confine, canale

## Neuron #45: 8 rzeczowników (wygrane w uczeniu: 79993)

Czasowniki: mandare (0.93), accennare (0.33), mantenere (0.12), vedere (0.07), proferire (0.00), crescere (0.00)

Rzeczowniki: lettiga, sfida, incettatore, offerta, luce, esercito, lato, messo

## Neuron #30: 7 rzeczowników (wygrane w uczeniu: 70000)

Czasowniki: aggiungere (0.80), riconoscere (0.60), fare (0.00), crescere (0.00), domandare (0.00), presentare (0.00)

Rzeczowniki: angustia, riga, temporale, disgraziato, convento, avanzo, filatoio

## Neuron #34: 7 rzeczowników (wygrane w uczeniu: 70004)

Czasowniki: aprire (0.95), spalancare (0.21), chiudere (0.20), spingere (0.09), cercare (0.04), vedere (0.04)

Rzeczowniki: lazzeretto, stradetta, bocca, finestra, uscio, sportello, adito

## Neuron #37: 7 rzeczowników (wygrane w uczeniu: 70138)

Czasowniki: usare (0.97), fare (0.14), riferire (0.11), avere (0.11), conoscere (0.08), portare (0.08)

Rzeczowniki: violenza, cittadino, compiacenza, artifizio, misericordia, arte, tratto

## Neuron #9: 6 rzeczowników (wygrane w uczeniu: 59989)

Czasowniki: ottenere (0.70), battere (0.67), dare (0.10), provare (0.10), ricevere (0.10), toccare (0.09)

Rzeczowniki: intento, felicità, palma, pugno, soddisfazione, dente

## Neuron #0: 5 rzeczowników (wygrane w uczeniu: 50000)

Czasowniki: pendere (0.68), fissare (0.63), chinare (0.34), stabilire (0.15), mantenere (0.07), cacciare (0.00)

Rzeczowniki: ritratto, generazione, prezzo, meta, passeggiero

## Neuron #2: 5 rzeczowników (wygrane w uczeniu: 49995)

Czasowniki: indicare (0.75), crescere (0.53), proferire (0.31), conoscere (0.22), stendere (0.00), raccogliere (0.00)

Rzeczowniki: numero, cupola, stato, fiducia, vocabolo

## Neuron #6: 5 rzeczowników (wygrane w uczeniu: 49993)

Czasowniki: aiutare (0.75), aspettare (0.49), accompagnare (0.34), prendere (0.14), chiamare (0.13), vedere (0.13)

Rzeczowniki: ospite, gesto, duca, donna, ritorno

## Neuron #13: 5 rzeczowników (wygrane w uczeniu: 49982)

Czasowniki: coprire (0.88), cacciare (0.44), conoscere (0.18), mandare (0.05), domandare (0.00), scrivere (0.00)

Rzeczowniki: mento, metà, pavimento, mancamento, urlo

## Neuron #15: 5 rzeczowników (wygrane w uczeniu: 49906)

Czasowniki: dimenticare (0.96), cessare (0.16), prendere (0.16), cominciare (0.08), avere (0.08), raccogliere (0.08)

Rzeczowniki: gravità, proponimento, timore, precauzione, guaio

## Neuron #49: 5 rzeczowników (wygrane w uczeniu: 49993)

Czasowniki: ripetere (0.98), avere (0.16), raccogliere (0.16), crescere (0.00), domandare (0.00), presentare (0.00)

Rzeczowniki: esame, canzone, formola, minaccia, meglio

## Neuron #1: 4 rzeczowników (wygrane w uczeniu: 40001)

Czasowniki: studiare (0.91), attaccare (0.24), annunziare (0.24), cominciare (0.24), raccogliere (0.00), dire (0.00)

Rzeczowniki: contegno, fandonia, apparizione, vicario

## Neuron #4: 4 rzeczowników (wygrane w uczeniu: 40000)

Czasowniki: distinguere (0.71), accrescere (0.71), raccogliere (0.00), perdere (0.00), toccare (0.00), tenere (0.00)

Rzeczowniki: oggetto, scroscio, persuasione, vanità

## Neuron #5: 4 rzeczowników (wygrane w uczeniu: 39981)

Czasowniki: presentare (0.96), mettere (0.20), scrivere (0.20), fare (0.00), chiudere (0.00), perdere (0.00)

Rzeczowniki: gruppo, rotolo, critica, dispaccio

## Neuron #8: 4 rzeczowników (wygrane w uczeniu: 39999)

Czasowniki: mangiare (0.89), scegliere (0.34), portare (0.16), fare (0.12), avere (0.12), dare (0.12)

Rzeczowniki: boccone, ultimo, pane, argomento

## Neuron #12: 4 rzeczowników (wygrane w uczeniu: 40001)

Czasowniki: ritirare (0.87), riferire (0.37), stendere (0.27), passare (0.07), alzare (0.07), cercare (0.07)

Rzeczowniki: adagio, strascico, braccio, dialogo

## Neuron #35: 4 rzeczowników (wygrane w uczeniu: 39993)

Czasowniki: godere (0.88), rimettere (0.35), avere (0.18), mantenere (0.18), accrescere (0.18), accompagnare (0.00)

Rzeczowniki: fama, comodo, credito, stomaco

## Neuron #40: 4 rzeczowników (wygrane w uczeniu: 39992)

Czasowniki: seguire (0.95), cercare (0.20), riprendere (0.17), fare (0.17), cacciare (0.00), provare (0.00)

Rzeczowniki: convoglio, indicazione, sentiero, corso

## Neuron #22: 3 rzeczowników (wygrane w uczeniu: 30000)

Czasowniki: finire (0.90), continuare (0.28), chiamare (0.28), lasciare (0.18), crescere (0.00), studiare (0.00)

Rzeczowniki: frase, racconto, conversa

## Neuron #32: 3 rzeczowników (wygrane w uczeniu: 30000)

Czasowniki: esprimere (0.92), indicare (0.27), nascondere (0.27), sapere (0.00), scegliere (0.00), annunziare (0.00)

Rzeczowniki: comando, impazienza, agitazione

## Neuron #44: 3 rzeczowników (wygrane w uczeniu: 29899)

Czasowniki: stringere (0.81), accettare (0.48), lasciare (0.34), crescere (0.00), tenere (0.00), mettere (0.00)

Rzeczowniki: manico, labbro, condizione

## Neuron #23: 2 rzeczowników (wygrane w uczeniu: 19996)

Czasowniki: scoprire (0.84), indicare (0.24), guardare (0.24), trovare (0.24), riconoscere (0.24), vedere (0.24)

Rzeczowniki: paese, campanile

## Neurony bez rzeczowników

brak

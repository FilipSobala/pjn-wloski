# Etap 5: klastry sieci Kohonena

Plik generuje `dodatkowe/som_duzy_korpus/src/etap5_kohonen.py`, nie edytować ręcznie. Analiza: `analiza.md`.

- Rzeczowników: 1000, czasowników (wymiar wektora): 100
- Neuronów: 50 (siatka 5 x 10), epok: 200, ziarno: 2026
- Błąd kwantyzacji przed uczeniem: 1.254, po uczeniu: 0.672
- Błąd topograficzny: 10.1%
- Neurony bez żadnego rzeczownika: 0

Dla każdego neuronu: czasowniki o największej wadze (co „lubi” neuron) i rzeczowniki, dla których jest zwycięzcą, od najbliższego.

## Inne ziarna losowania

| Ziarno | Puste neurony | Błąd kwantyzacji |
|---|---|---|
| 1 | 0 | 0.672 |
| 2 | 0 | 0.673 |
| 3 | 0 | 0.671 |
| 4 | 0 | 0.671 |
| 5 | 0 | 0.674 |

## Neuron #0 (wiersz 0, kolumna 0): 28 rzeczowników

Czasowniki: vedere (0.36), lasciare (0.28), attraversare (0.27), guardare (0.22), abbandonare (0.17), trovare (0.16)

Rzeczowniki: città, stanza, camera, villaggio, sala, spazio, campo, paese, letto, piazza, bottega, giardino, fiume, lago, valle, isola, banco, campagna, foresta, scuola, capanna, teatro, porto, pianura, appartamento, cortile, capitale, distanza

## Neuron #1 (wiersz 0, kolumna 1): 20 rzeczowników

Czasowniki: vedere (0.33), lasciare (0.23), trovare (0.20), guardare (0.20), tenere (0.18), abbandonare (0.15)

Rzeczowniki: casa, luogo, cavallo, carrozza, villa, nemico, terra, ora, via, momento, prigioniero, castello, strada, compagnia, istante, ospite, preda, minuto, vittima, avversario

## Neuron #2 (wiersz 0, kolumna 2): 34 rzeczowników

Czasowniki: vedere (0.34), guardare (0.24), trovare (0.21), dire (0.20), conoscere (0.19), chiamare (0.19)

Rzeczowniki: padre, donna, signore, amico, uomo, madre, fratello, marito, moglie, mamma, compagno, figlio, padrone, ragazzo, figliuolo, giovane, gente, fanciulla, figliuola, signorina, sorella, nipote, babbo, ragazza, personaggio, zio, cugino, fanciullo, cane, volta, maestro, gentiluomo, vicino, pittore

## Neuron #3 (wiersz 0, kolumna 3): 39 rzeczowników

Czasowniki: vedere (0.31), dire (0.28), chiamare (0.22), gridare (0.21), guardare (0.20), trovare (0.15)

Rzeczowniki: conte, duca, dottore, regina, vecchio, marchesa, marchese, ministro, capitano, principe, contessa, cavaliere, professore, servitore, barone, prete, marinaio, sig, duchessa, giovine, servo, poeta, avvocato, giovanotto, giovinetta, oste, generale, domestico, contadino, medico, studente, ufficiale, mozzo, viaggiatore, cameriera, cameriere, baronessa, visitatore, padrona

## Neuron #4 (wiersz 0, kolumna 4): 9 rzeczowników

Czasowniki: dire (0.32), vedere (0.15), leggere (0.14), scrivere (0.12), trovare (0.11), ascoltare (0.10)

Rzeczowniki: preghiera, motto, sciocchezza, bugia, canzone, parolina, messa, silenzio, sillaba

## Neuron #5 (wiersz 0, kolumna 5): 23 rzeczowników

Czasowniki: seguire (0.20), continuare (0.17), riprendere (0.16), cominciare (0.15), ascoltare (0.13), finire (0.12)

Rzeczowniki: discorso, viaggio, racconto, lettura, studio, conversazione, corso, colloquio, giro, discussione, processo, ufficio, cammino, dialogo, canto, operazione, confessione, politica, visita, marcia, osservazione, tradizione, sistema

## Neuron #6 (wiersz 0, kolumna 6): 25 rzeczowników

Czasowniki: vedere (0.22), seguire (0.17), compiere (0.16), sapere (0.14), aspettare (0.13), raccontare (0.11)

Rzeczowniki: atto, scena, miracolo, vittoria, movimento, avvenimento, destino, gesto, minaccia, lotta, guerra, visione, sacrificio, rivoluzione, incontro, ritorno, vendetta, successo, arrivo, impresa, vicenda, scoppio, patto, missione, servigio

## Neuron #7 (wiersz 0, kolumna 7): 19 rzeczowników

Czasowniki: vedere (0.28), sapere (0.18), sentire (0.17), portare (0.15), conoscere (0.15), dimenticare (0.13)

Rzeczowniki: pericolo, età, dovere, novità, conseguenza, lacrima, sventura, trionfo, obbligo, azione, capriccio, disgrazia, tempesta, sforzo, passato, rossore, debito, fenomeno, intento

## Neuron #8 (wiersz 0, kolumna 8): 22 rzeczowników

Czasowniki: vedere (0.26), sentire (0.23), provare (0.22), esprimere (0.15), portare (0.15), conoscere (0.14)

Rzeczowniki: dolore, miseria, specie, debolezza, necessità, confusione, pena, stupore, effetto, bontà, meraviglia, difetto, impossibilità, vanità, odio, contrasto, difficoltà, differenza, ammirazione, danno, contrario, sorpresa

## Neuron #9 (wiersz 0, kolumna 9): 33 rzeczowników

Czasowniki: provare (0.34), sentire (0.30), dare (0.21), mettere (0.20), esprimere (0.20), vedere (0.19)

Rzeczowniki: inquietudine, tenerezza, sentimento, desiderio, gioia, orrore, dolcezza, paura, piacere, simpatia, tentazione, passione, tristezza, emozione, angoscia, terrore, vergogna, contentezza, pietà, commozione, compiacenza, impressione, imbarazzo, volontà, turbamento, timore, entusiasmo, ripugnanza, voluttà, curiosità, sensazione, pentimento, resistenza

## Neuron #10 (wiersz 1, kolumna 0): 25 rzeczowników

Czasowniki: vedere (0.41), guardare (0.29), lasciare (0.21), passare (0.15), scorgere (0.12), mettere (0.11)

Rzeczowniki: muro, monte, stella, sole, striscia, tetto, fantasma, mare, macchia, nuvola, cielo, palazzo, gruppo, parete, massa, fila, montagna, luna, costa, monumento, interlocutore, colonna, orizzonte, piedino, riva

## Neuron #11 (wiersz 1, kolumna 1): 18 rzeczowników

Czasowniki: vedere (0.39), guardare (0.22), trovare (0.19), lasciare (0.19), cercare (0.15), mettere (0.14)

Rzeczowniki: albero, ritratto, bastimento, figura, rivale, barca, pianta, quadro, nido, tipo, traccia, angolo, statua, rovina, folla, lato, profilo, orma

## Neuron #12 (wiersz 1, kolumna 2): 17 rzeczowników

Czasowniki: vedere (0.35), trovare (0.22), guardare (0.18), lasciare (0.17), dare (0.16), amare (0.16)

Rzeczowniki: bambino, figlia, persona, soldato, creatura, famiglia, sorriso, fidanzato, sposo, dama, lagrima, parente, amante, cavaliero, popolo, sera, animale

## Neuron #13 (wiersz 1, kolumna 3): 1 rzeczowników

Czasowniki: vedere (0.26), dire (0.18), trovare (0.17), portare (0.14), mandare (0.13), ricevere (0.13)

Rzeczowniki: mattina

## Neuron #14 (wiersz 1, kolumna 4): 17 rzeczowników

Czasowniki: leggere (0.32), scrivere (0.28), mettere (0.15), trovare (0.14), vedere (0.14), portare (0.13)

Rzeczowniki: romanzo, articolo, verso, pagina, riga, poesia, bigliettino, capitolo, novella, commedia, trattato, condanna, iscrizione, autore, gazzetta, corrispondenza, periodo

## Neuron #15 (wiersz 1, kolumna 5): 15 rzeczowników

Czasowniki: dare (0.17), leggere (0.17), scrivere (0.16), vedere (0.15), mettere (0.14), lasciare (0.14)

Rzeczowniki: parola, giorno, opera, dramma, storia, lavoro, passo, sentenza, frase, descrizione, relazione, promessa, domanda, tragedia, complimento

## Neuron #16 (wiersz 1, kolumna 6): 15 rzeczowników

Czasowniki: sapere (0.22), vedere (0.20), conoscere (0.17), dare (0.15), dire (0.15), mettere (0.12)

Rzeczowniki: cosa, fatto, caso, sogno, particolare, anno, disegno, progetto, sorte, uso, inglese, proposito, latino, avventura, francese

## Neuron #17 (wiersz 1, kolumna 7): 19 rzeczowników

Czasowniki: vedere (0.21), sapere (0.20), conoscere (0.19), dare (0.18), dire (0.16), amare (0.14)

Rzeczowniki: amore, male, verità, arte, dio, bene, intenzione, colpa, fine, errore, mistero, matrimonio, grado, giovinezza, patria, scopo, vero, delitto, genere

## Neuron #18 (wiersz 1, kolumna 8): 15 rzeczowników

Czasowniki: sentire (0.27), dare (0.23), perdere (0.19), vedere (0.17), mettere (0.16), provare (0.14)

Rzeczowniki: affetto, dignità, senso, grandezza, gioventù, potenza, moto, pregio, amicizia, carne, superiorità, affezione, presenza, rispetto, armonia

## Neuron #19 (wiersz 1, kolumna 9): 23 rzeczowników

Czasowniki: sentire (0.38), mettere (0.28), dare (0.27), provare (0.27), vedere (0.12), vincere (0.12)

Rzeczowniki: rimorso, bisogno, malinconia, soggezione, compassione, brivido, spavento, tremito, freddo, sgomento, spasimo, amarezza, fremito, fascino, tormento, voglia, peso, brividio, ribrezzo, orgoglio, impeto, febbre, vuoto

## Neuron #20 (wiersz 2, kolumna 0): 18 rzeczowników

Czasowniki: passare (0.33), vedere (0.28), toccare (0.17), guardare (0.14), lasciare (0.13), mettere (0.11)

Rzeczowniki: processione, carro, confine, notte, onda, mese, cima, seno, limite, fantasia, inverno, soglia, lembo, giornata, ponte, serata, altezza, meta

## Neuron #21 (wiersz 2, kolumna 1): 14 rzeczowników

Czasowniki: vedere (0.34), mettere (0.19), passare (0.18), dare (0.17), mandare (0.16), guardare (0.15)

Rzeczowniki: ombra, riflesso, coppia, raggio, nave, diavolo, tratto, fumo, esercito, fiamma, lampo, macchina, guardia, ostacolo

## Neuron #22 (wiersz 2, kolumna 2): 18 rzeczowników

Czasowniki: vedere (0.26), portare (0.26), prendere (0.18), dare (0.17), trovare (0.17), guardare (0.17)

Rzeczowniki: fiore, acqua, corpo, luce, dozzina, cadavere, oggetto, pezzo, rosa, avanzo, ferito, morto, oro, ramo, bestia, foglia, filo, mazzolino

## Neuron #23 (wiersz 2, kolumna 3): 21 rzeczowników

Czasowniki: portare (0.28), ricevere (0.22), mandare (0.20), trovare (0.15), dare (0.15), prendere (0.15)

Rzeczowniki: gioiello, saluto, quantità, copia, regalo, milione, telegramma, palla, messaggio, dono, carezza, invito, offesa, vino, eredità, offerta, omaggio, benefizio, vento, proposta, tributo

## Neuron #24 (wiersz 2, kolumna 4): 17 rzeczowników

Czasowniki: portare (0.24), leggere (0.21), mettere (0.19), dare (0.18), prendere (0.17), trovare (0.17)

Rzeczowniki: lettera, biglietto, libro, carta, giornale, volume, paio, titolo, dispaccio, nota, documento, centinaio, scritto, memoria, firma, manoscritto, data

## Neuron #25 (wiersz 2, kolumna 5): 19 rzeczowników

Czasowniki: dare (0.20), vedere (0.19), lasciare (0.17), mettere (0.17), trovare (0.17), prendere (0.16)

Rzeczowniki: parte, vita, poco, nome, anima, pensiero, numero, resto, mondo, tempo, cuore, lingua, linea, filosofia, affare, italiano, piano, questione, problema

## Neuron #26 (wiersz 2, kolumna 6): 22 rzeczowników

Czasowniki: dare (0.24), trovare (0.21), conoscere (0.20), vedere (0.18), sapere (0.18), mettere (0.16)

Rzeczowniki: ragione, idea, punto, stato, legge, causa, segreto, natura, motivo, cagione, condizione, società, esistenza, opinione, circostanza, lettore, concetto, rapporto, ideale, scienza, condotta, linguaggio

## Neuron #27 (wiersz 2, kolumna 7): 19 rzeczowników

Czasowniki: dare (0.31), perdere (0.20), vedere (0.18), conoscere (0.16), trovare (0.15), mettere (0.15)

Rzeczowniki: virtù, forza, bellezza, carattere, valore, qualità, spirito, diritto, ingegno, tesoro, potere, tanto, realtà, energia, merito, significato, intelligenza, genio, governo

## Neuron #28 (wiersz 2, kolumna 8): 25 rzeczowników

Czasowniki: perdere (0.35), dare (0.30), mettere (0.20), sentire (0.16), conservare (0.14), vedere (0.13)

Rzeczowniki: speranza, coscienza, sicurezza, sangue, coraggio, freschezza, illusione, fiducia, umore, calma, serenità, stima, autorità, appetito, impero, amor, pazienza, conoscenza, cervello, equilibrio, vista, regno, mente, bussola, scialuppa

## Neuron #29 (wiersz 2, kolumna 9): 19 rzeczowników

Czasowniki: sentire (0.30), dare (0.27), mettere (0.25), mandare (0.21), udire (0.18), portare (0.12)

Rzeczowniki: grido, lamento, suono, fischio, soffio, sospiro, odore, profumo, esclamazione, voce, gemito, calore, respiro, urlo, musica, riso, rumore, eco, radice

## Neuron #30 (wiersz 3, kolumna 0): 23 rzeczowników

Czasowniki: toccare (0.24), vedere (0.23), mettere (0.18), guardare (0.16), tenere (0.15), mostrare (0.13)

Rzeczowniki: punta, fronte, piede, faccia, volto, petto, viso, corda, collo, orecchio, guancia, spalla, dente, polso, ginocchio, tappeto, pupilla, pochino, suolo, orologio, campanello, attenzione, tasto

## Neuron #31 (wiersz 3, kolumna 1): 14 rzeczowników

Czasowniki: vedere (0.25), portare (0.24), mettere (0.23), tenere (0.16), dare (0.14), lasciare (0.11)

Rzeczowniki: naso, gamba, capello, pietra, cassa, osso, ala, catena, palma, sguardo, ferro, vela, cerchio, ghiaccio

## Neuron #32 (wiersz 3, kolumna 2): 22 rzeczowników

Czasowniki: portare (0.35), mettere (0.25), prendere (0.24), vedere (0.21), dare (0.18), lasciare (0.16)

Rzeczowniki: panno, piatto, abito, anello, cappellino, bimbo, diamante, pelle, vestito, corona, croce, vaso, valigia, veste, guanto, maschera, polvere, lume, scarpa, tavola, tesore, camicia

## Neuron #33 (wiersz 3, kolumna 3): 18 rzeczowników

Czasowniki: prendere (0.34), portare (0.32), dare (0.21), mettere (0.18), mandare (0.13), vedere (0.13)

Rzeczowniki: denaro, roba, bottiglia, tazza, bicchiere, mazzo, quattrino, moneta, caffè, danaro, carico, posta, fascio, scudo, boccone, cibo, baule, lutto

## Neuron #34 (wiersz 3, kolumna 4): 6 rzeczowników

Czasowniki: prendere (0.38), dare (0.17), mettere (0.16), vedere (0.15), portare (0.14), lasciare (0.14)

Rzeczowniki: cura, interesse, dimora, influenza, servizio, partita

## Neuron #35 (wiersz 3, kolumna 5): 15 rzeczowników

Czasowniki: dare (0.29), prendere (0.28), vedere (0.20), trovare (0.17), mutare (0.15), conoscere (0.15)

Rzeczowniki: forma, colore, espressione, aria, disposizione, accento, giuoco, animo, quartiere, fisonomia, indirizzo, contegno, indole, costume, dubbio

## Neuron #36 (wiersz 3, kolumna 6): 15 rzeczowników

Czasowniki: dare (0.31), trovare (0.27), vedere (0.20), cercare (0.17), conoscere (0.14), prendere (0.12)

Rzeczowniki: modo, mezzo, argomento, fondo, soggetto, tulipano, materia, origine, elemento, scrittore, varietà, termine, terreno, tela, base

## Neuron #37 (wiersz 3, kolumna 7): 21 rzeczowników

Czasowniki: dare (0.39), vedere (0.22), trovare (0.18), cercare (0.14), portare (0.14), perdere (0.12)

Rzeczowniki: pace, segno, prova, immagine, ricchezza, felicità, principio, morte, fortuna, spettacolo, rappresentazione, imagine, gloria, festa, dote, battaglia, scandalo, avvenire, unità, serie, attacco

## Neuron #38 (wiersz 3, kolumna 8): 18 rzeczowników

Czasowniki: dare (0.41), perdere (0.22), lasciare (0.18), mettere (0.17), vedere (0.17), portare (0.14)

Rzeczowniki: giudizio, fede, somma, soldo, salute, libertà, splendore, meglio, frutto, facoltà, impronta, onore, centesimo, metà, ricordo, vantaggio, migliaio, sostanza

## Neuron #39 (wiersz 3, kolumna 9): 11 rzeczowników

Czasowniki: dare (0.52), sentire (0.16), prendere (0.15), mettere (0.14), vedere (0.11), perdere (0.11)

Rzeczowniki: importanza, sapore, rilievo, sospetto, lezione, baco, tocco, colpo, concerto, disperazione, incanto

## Neuron #40 (wiersz 4, kolumna 0): 20 rzeczowników

Czasowniki: aprire (0.28), chiudere (0.23), tenere (0.22), vedere (0.18), mettere (0.13), stringere (0.13)

Rzeczowniki: bocca, occhio, porta, labbro, uscio, finestra, portone, sportello, imposta, vetro, cassetta, ventaglio, palpebra, registro, cassetto, portiera, fianco, ciglio, freno, legame

## Neuron #41 (wiersz 4, kolumna 1): 24 rzeczowników

Czasowniki: tenere (0.30), mettere (0.21), alzare (0.19), prendere (0.18), agitare (0.17), portare (0.17)

Rzeczowniki: mano, dito, testa, braccio, bastone, destra, testina, bandiera, capo, manina, mazza, mento, indice, gomito, muso, coda, velo, tenda, pugno, membra, broncio, bordone, conferenza, assedio

## Neuron #42 (wiersz 4, kolumna 2): 22 rzeczowników

Czasowniki: prendere (0.31), tenere (0.27), portare (0.25), mettere (0.20), gettare (0.15), lasciare (0.15)

Rzeczowniki: cappello, fucile, spada, coltello, penna, pistola, arma, fazzoletto, berretto, foglio, strumento, chiave, mantello, sacco, canna, carabina, redine, lanterna, briglia, sciabola, ombrello, cordone

## Neuron #43 (wiersz 4, kolumna 3): 15 rzeczowników

Czasowniki: prendere (0.40), portare (0.17), vedere (0.16), tenere (0.16), mettere (0.15), accendere (0.15)

Rzeczowniki: involto, borsa, scatola, sedia, candela, seggiola, fuoco, portafoglio, busta, scala, rema, sigaretta, lampada, sigaro, pipa

## Neuron #44 (wiersz 4, kolumna 4): 26 rzeczowników

Czasowniki: prendere (0.55), pigliare (0.25), riprendere (0.15), dare (0.15), vedere (0.11), trovare (0.09)

Rzeczowniki: largo, possesso, slancio, sopravvento, determinazione, decisione, precauzione, risoluzione, mossa, piega, bagno, palco, rivincita, boccata, partito, impegno, sonno, volo, fuga, difesa, medicina, mira, corsa, treno, fiato, accordo

## Neuron #45 (wiersz 4, kolumna 5): 18 rzeczowników

Czasowniki: prendere (0.41), dare (0.30), pigliare (0.19), trovare (0.18), vedere (0.16), cercare (0.13)

Rzeczowniki: posto, atteggiamento, aspetto, gusto, briga, misura, vigore, tinta, direzione, sembianza, abitudine, diletto, tono, posizione, contorno, attitudine, sentiero, sviluppo

## Neuron #46 (wiersz 4, kolumna 6): 21 rzeczowników

Czasowniki: trovare (0.37), cercare (0.31), dare (0.29), offrire (0.15), lasciare (0.15), vedere (0.15)

Rzeczowniki: ricovero, pretesto, asilo, appoggio, riposo, soluzione, alloggio, uscita, occasione, passaggio, appiglio, modello, rifugio, rimedio, goccia, scusa, maniera, occupazione, impiego, guida, sollievo

## Neuron #47 (wiersz 4, kolumna 7): 22 rzeczowników

Czasowniki: dare (0.37), chiedere (0.22), trovare (0.21), cercare (0.20), domandare (0.18), aspettare (0.16)

Rzeczowniki: conforto, aiuto, spiegazione, consolazione, pane, risposta, grazia, lira, soccorso, compenso, franco, dolce, ospitalità, pranzo, ispirazione, colazione, protezione, elemosina, conto, cena, favore, giustizia

## Neuron #48 (wiersz 4, kolumna 8): 23 rzeczowników

Czasowniki: dare (0.50), chiedere (0.20), ricevere (0.17), ottenere (0.17), domandare (0.15), prendere (0.14)

Rzeczowniki: benedizione, bacio, ordine, consenso, notizia, licenza, istruzione, consiglio, udienza, dimissione, cenno, permesso, soddisfazione, informazione, confidenza, voto, lode, comando, congedo, premio, parere, prezzo, risultato

## Neuron #49 (wiersz 4, kolumna 9): 37 rzeczowników

Czasowniki: dare (0.69), prendere (0.12), ricevere (0.11), vedere (0.10), sentire (0.08), aspettare (0.07)

Rzeczowniki: sobbalzo, capatina, risalto, retta, ascolto, spinta, balzo, saggio, convegno, fastidio, mancia, calcio, molestia, avviso, caccia, noia, appuntamento, latte, guizzo, scossa, segnale, indizio, sfogo, apparenza, esempio, stretta, torto, dispiacere, addio, impulso, commissione, occhiata, incarico, indicazione, adito, educazione, assalto

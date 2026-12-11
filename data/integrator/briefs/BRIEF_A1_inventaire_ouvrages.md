# Brief A1 — Inventaire transparent des ouvrages côtiers des Îles-de-la-Madeleine

Date : 2026-12-09 · Branche A1 · Tâche : **ce qui a été fait, où, quand, combien, et avec quel résultat publié.**

## Contexte commun (identique dans les cinq briefs)

**Projet :** érosion et submersion côtières aux Îles-de-la-Madeleine (Québec). Défi de design et de modélisation : protéger la côte **en se servant de la nature**, c'est-à-dire en remettant en marche le cycle naturel du sable (mer → plage → dune → retour à la plage en tempête) au lieu de le bloquer.

**Ce qui est déjà connu (à vérifier, pas à recopier) :**
- Recharges réalisées : La Grave (gravier, 2021, environ 75 000 t sur 640 m) ; Cap-aux-Meules (gravier sur noyau de grès local, 2022) ; Pointe-aux-Loups, route 199 (sable dragué dans le chenal de la Grande Entrée, plus d'un kilomètre, 37,3 M$ annoncés en 2023) ; recharges annuelles le long de la route 199 avec du sable de dragage portuaire.
- À venir : La Martinique, route 199, environ 2 km (tubes en géotextile, enrochements, recharge, reprofilage de dune, clôtures à sable), début prévu d'ici l'automne 2026.
- Un mémoire de l'UQAR (2025) conclut que les recharges peuvent être efficaces au Québec, mais que l'absence d'état de référence et le manque de suivi après les travaux limitent leur évaluation.
- Les bilans gouvernementaux publient des montants engagés, pas des dépenses réelles ni des résultats mesurés.

**Idée de design à tester (hypothèse, pas conclusion) :** un dépôt unique et plus gros placé en amont de la dérive littorale (« moteur de sable »), combiné à des clôtures à sable et à la végétalisation des dunes pour capter le sable que le vent pousse aujourd'hui sur la route 199. Source de sable : le dragage déjà nécessaire des ports et chenaux.

**Organisation :** cinq branches indépendantes (A0 à A4) travaillent en parallèle sans se voir. Chacune a sa propre tâche. A0 intègre et vérifie. Les résultats de chaque branche sont gardés tels quels.

## Règles de travail (obligatoires)

1. **Aucune invention.** Une valeur introuvable s'écrit « introuvable » et va au registre des lacunes. Ne jamais estimer de mémoire.
2. **Chaque valeur chiffrée** porte : unité, source (titre, auteur ou organisme, année, URL ou DOI), page ou tableau, date de consultation, et un niveau de preuve : **A** (document officiel, données d'un organisme public, revue à comité de lecture), **B** (rapport technique, mémoire ou thèse, document municipal), **C** (média, site commercial, témoignage).
3. **Séparer faits et interprétations.** Annoncé n'est pas réalisé ; engagé n'est pas dépensé ; prévu n'est pas construit. Toujours préciser lequel.
4. **Plages** (min / central / max) pour toute valeur destinée au modèle, avec le contexte d'origine.
5. **Conflits entre sources :** les garder tous les deux, avec leurs sources, dans le registre des conflits.
6. **Aucun nom d'outil d'IA** dans les fichiers livrés. Si une attribution est nécessaire, utiliser l'étiquette de branche.
7. **Droits d'auteur :** citations de moins de 15 mots, une par source ; sinon paraphrase. Les images ne sont pas recopiées : on donne leur lien, leur date et leur source.
8. **Ne contacter personne.** Lister seulement les organismes et la donnée à leur demander.
9. **Livraison :** un dossier `Iles_<branche>/` zippé, avec un `README.md` de provenance, les fichiers de données (CSV en UTF-8, séparateur virgule, une ligne d'en-tête), un `lacunes.md` et un `conflits.md`, plus une synthèse de 2 pages maximum (`synthese.md`).


## Ta tâche

Construire le registre le plus complet possible de toutes les interventions de protection côtière aux Îles-de-la-Madeleine depuis 2000 : recharges de plage (sable, gravier), enrochements, riprap, épis, tubes en géotextile, murs, reprofilage et végétalisation de dunes, clôtures à sable, relocalisations de bâtiments ou de routes, travaux d'urgence.

Pour chaque intervention, une ligne avec :
- identifiant, site (nom et coordonnées approximatives en degrés décimaux), cellule de côte si connue ;
- maître d'ouvrage (municipalité, ministère des Transports, autre) ;
- type d'ouvrage, matériaux, origine des matériaux (local, importé, dragué : d'où ?) ;
- longueur protégée (m), volume ou masse (m³ ou t), granulométrie si disponible ;
- dates : annonce, autorisation, début, fin des travaux ;
- coûts : annoncé, engagé, réel, en précisant lequel, avec l'année du dollar ; source du financement (programme) ;
- statut : annoncé / autorisé / en cours / terminé / introuvable ;
- suivi après travaux : existe-t-il ? par qui ? résultats publiés ? (volume restant, largeur de plage, entretien ou recharge supplémentaire) ;
- liens vers les documents et vers des photos datées (sans les recopier).

## Où chercher (non exhaustif)

Registre des évaluations environnementales du Québec (dossiers et décrets de soustraction) ; Gazette officielle ; communiqués du gouvernement et des ministères ; pages de projets du ministère des Transports (route 199) ; documents et procès-verbaux de la Municipalité des Îles-de-la-Madeleine (cadre d'intervention 2023, présentations, bilans) ; bilans annuels du Bureau de projets en érosion et submersion côtières ; Cadre pour la prévention de sinistres ; mémoires et rapports UQAR (LDGIZC) ; Ouranos (analyses coûts-avantages) ; BAPE ; appels d'offres publics (SEAO) pour les montants des contrats.

## Livrables

- `L1_registre_ouvrages.csv` (une ligne par intervention, colonnes ci-dessus).
- `L1_couts_par_metre.csv` : pour chaque ouvrage terminé avec coût et longueur connus, coût par mètre (dollars de l'année indiquée) ; ne rien calculer si une des deux valeurs manque.
- `L1_suivis.md` : liste des suivis publiés et de leurs résultats ; liste explicite des ouvrages sans suivi publié.
- `lacunes.md`, `conflits.md`, `synthese.md`, `README.md`.

## Critères d'acceptation

- Les ouvrages connus (La Grave, Cap-aux-Meules, Pointe-aux-Loups, recharges annuelles de la route 199, La Martinique, Gros-Cap, travaux d'urgence de 2018 et après) sont tous présents ou expliqués.
- Chaque montant est qualifié : annoncé, engagé ou réel.
- Le registre distingue clairement ce qui est construit de ce qui est prévu.

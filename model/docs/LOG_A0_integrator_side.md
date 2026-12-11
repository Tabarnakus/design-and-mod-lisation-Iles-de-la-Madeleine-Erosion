# LOG — Branche A0 (Modèle du bilan de sable, intégration et vérification)

- Date : 2026-12-09
- Branche : A0
- Document de référence : BRIEF_A0_modele_bilan_sable.md

## Journal des actions

### 2026-12-09 — 12:01 à 12:05 (HNE)
- Lecture intégrale du brief A0.
- Livrable intermédiaire 1 produit : `A0_structure_modele.md` (structure du modèle avant données).
- Prototype : `code/bilan_sable.py` (stocks plage/dune/avant-côte par nœud, 5 comptes externes, ligne de rivage one-line, critères pass/fail).
- Tests : `tests/test_bilan_sable.py`, 7/7 réussis (bilan fermé < 1e-12 relatif ; diffusion à angle faible ; instabilité à angle élevé ; effet des clôtures ; fraction retenue ; refus d'un pas instable).
- Mesure : 2 000 pas, 20 dépôts → résidu max 2,1e-7 m³ sur ~3,3e5 m³ (≈ 6e-13 relatif, arrondi seulement).
- Aucune donnée des Îles utilisée : valeurs des tests synthétiques, déclarées comme telles.

### 2026-12-09 — 12:20 (HNE)
- Dépôt dans le dossier partagé : `Iles_A0.zip` + ce log.
- Inventaire du dossier : briefs A0–A5 ; livrable `Iles_A1.zip` ; logs A2 et A3 ; note A5.

## Points du brief signalés (détail : section 1 de A0_structure_modele.md)
1. Tonnes → m³ : masse volumique et porosité à sourcer.
2. La Grave et Cap-aux-Meules = gravier ; seule Pointe-aux-Loups calibre le cas sable.
3. Le one-line ne gère pas le profil en travers : boîtes plage/dune/avant-côte ajoutées.
4. Niveau marin (Bruun) = transfert interne vers l'avant-côte, pas une perte.
5. Calibration possiblement impossible sans levés avant/après : repli déclaré.
6. Coût calculé sur montants engagés, étiquetés « engagé ».
7. Cellules, horizon et pas de temps non fixés : proposition 30 ans, cellules provisoires.
8. Vagues à angle élevé : instabilité physique à distinguer de l'instabilité numérique (test de raffinement obligatoire).

## Donnée à ajouter aux demandes
- Volumes de sable retiré de la route 199 (m³/an) : seule mesure directe pour calibrer l'éolien.

## Prochaine étape
- `A0_revue_A1_A4.md` : ouvrir `Iles_A1.zip` et les livrables A2–A4 dès leur dépôt, contrôle aléatoire ≥ 10 % des sources (graine notée), puis branchement des paramètres dans le modèle.

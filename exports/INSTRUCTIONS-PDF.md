# ═══════════════════════════════════════════════════════════════════════════════
# GÉNÉRATION DU PDF — INSTRUCTIONS
# ═══════════════════════════════════════════════════════════════════════════════

## MÉTHODE RECOMMANDÉE (Qualité Premium)

### Étape 1 : Lancer le serveur local

```powershell
cd C:\hermes-guide
mkdocs serve
```

### Étape 2 : Ouvrir le site dans le navigateur

http://127.0.0.1:8000

### Étape 3 : Accéder à la version imprimable

Le plugin print-site ajoute un lien "Version imprimable" dans la navigation.
Cliquez dessus pour afficher tout le guide sur une seule page.

OU

Accéder directement à : http://127.0.0.1:8000/print-site/

### Étape 4 : Imprimer en PDF

1. **Ctrl + P** (ou Cmd + P sur Mac)
2. **Destination** : "Enregistrer au format PDF"
3. **Options** :
   - ✅ Marges : **Aucune**
   - ✅ Graphiques d'arrière-plan : **Coché**
   - ❌ En-têtes et pieds de page : **Décoché**
   - ✅ Pages : **Toutes**
4. **Enregistrer sous** : `C:\hermes-guide\exports\Hermes-Agent-Ultimate-Guide.pdf`

---

## MÉTHODE ALTERNATIVE (Chapitre par chapitre)

Si la version complète est trop volumineuse :

### Pour chaque chapitre :

1. Ouvrir le chapitre (ex: http://127.0.0.1:8000/01-presentation/)
2. **Ctrl + P**
3. Enregistrer en PDF
4. Nommer : `01-Presentation.pdf`, `02-Installation.pdf`, etc.

### Fusionner les PDFs (optionnel)

Avec un outil comme :
- PDF24 (gratuit)
- Adobe Acrobat
- En ligne : iLovePDF, SmallPDF

---

## QUALITÉ ATTENDUE

Le PDF doit comporter :

✅ Couverture avec titre "HERMES AGENT — Ultimate Handbook"
✅ 21 chapitres complets
✅ Table des matières
✅ Pagination
✅ Liens cliquables
✅ Code lisible avec coloration syntaxique
✅ Tableaux correctement dimensionnés
✅ Aucun débordement
✅ Aucune coupure de blocs de code
✅ Mode clair ou sombre (au choix)

---

## RÉSOLUTION DES PROBLÈMES

### Problème : Le PDF est trop volumineux

**Solution :**
- Générer par sections (5 chapitres à la fois)
- Fusionner ensuite

### Problème : Code coupé sur les pages

**Solution :**
- Dans les options d'impression : "Échelle" → "Ajuster à la page"
- Ou utiliser un format de papier plus grand (A3 si disponible)

### Problème : Couleurs incorrectes

**Solution :**
- Vérifier que "Graphiques d'arrière-plan" est coché
- Changer le thème (clair/sombre) avant impression

---

## EMPLACEMENT FINAL

`C:\hermes-guide\exports\Hermes-Agent-Ultimate-Guide.pdf`

Taille estimée : 5-15 MB (selon compression)
Nombre de pages : ~150-200 pages

# ═══════════════════════════════════════════════════════════════════════════════
# FIN DES INSTRUCTIONS
# ═══════════════════════════════════════════════════════════════════════════════

# Array Maker

Module Maya utilisé pour créer des arrays d'objets. Il ajoute un shelf **MakeArray** avec un bouton qui ouvre une fenêtre PySide6 permettant de personnaliser et créer un array.

## Installation

1. Copie **`make_array.mod`** et le dossier **`make_array`** dans le dossier `modules` de Maya, côte à côte : `C:\Users\<nom>\Documents\maya\modules`
>Note : Si le dossier `modules` n'existe pas, crée-le.
2. Redémarre Maya complètement (un module n'est lu qu'au démarrage).
3. Un onglet **MakeArray** apparaît dans le shelf.

## Utilisation

1. Clique sur l'onglet **MakeArray** du shelf, puis sur le bouton **Array**.
2. Sélectionne l'objet que tu veux utiliser pour créer l'array. Si tu n'as aucun objet, mais que tu veux tout de même tester l'outil, appuie sur le bouton **Import Suzanne** dans l'onglet **Suzanne** pour importer un mesh de singe.
3. Dans l'onglet **Array**, sélectionne le type d'array (en ligne ou en cercle), puis personnalise les options de création, comme le nombre d'itérations en X, en Y et en Z, ou l'espace entre chaque itération. Tu peux aussi modifier les transformations de début et de fin de l'array, afin d'avoir un changement graduel de scale, de 1 à 0, par exemple.
4. Dans l'onglet **Randomness**, modifie les valeurs minimum et maximum, puis utilise les sliders pour appliquer ces valeurs aux éléments de l'array.
5. Dans l'onglet **Array**, coche l'option **Merge Geometry** pour obtenir un seul objet unifié, ou laisse le vide pour obtenir tous les objets de manière individuelle.
6. Dans l'onglet **Array**, clique sur **Accept** pour confirmer les options et créer l'array voulu, ou clique sur **Cancel** pour tout annuler.
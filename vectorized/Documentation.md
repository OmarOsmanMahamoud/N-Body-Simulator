# Documentation — Vectorisation des méthodes numériques
**21 décembre 2026 — 22h22**

## 1. Création du dossier `vectorized`

Le 20 décembre 2026, j'ai commencé à créer le dossier `vectorized`. L'objectif de ce dossier est de reprendre le programme de simulation gravitationnelle à N corps que j'avais développé durant l'été, dans sa version scalaire, et d'en proposer une implémentation vectorisée.

L'idée est de remplacer progressivement les opérations effectuées individuellement sur chaque corps par des opérations vectorielles, afin de simplifier les calculs et, à terme, d'améliorer les performances du programme en le rendant plus compact et lisible.

## 2. Premières implémentations : RK4 et Euler symplectique

Le 20 décembre, j'ai mis en ligne deux premières implémentations : une méthode de Runge-Kutta d'ordre 4 (RK4) et une méthode d'Euler symplectique.

Je pensais avoir correctement reproduit ces deux méthodes, mais j'ai découvert par la suite que mes implémentations étaient erronées. Je ne comprenais alors pas précisément l'origine des problèmes.

J'ai notamment posé une question sur le forum Stack Exchange, dans la section [*Computational Science*](https://scicomp.stackexchange.com/). Les commentaires reçus m'ont permis de comprendre que mon implémentation du RK4 comportait une erreur : je ne terminais pas le calcul d'une étape intermédiaire pour l'ensemble des corps avant de passer à la suivante. Je calculais ainsi les termes de $k_2$, $k_3$ et $k_4$ alors que le calcul de $k_1$ n'avait pas encore été effectué pour tous les corps du système.

Je ne comprenais cependant pas encore concrètement en quoi cette organisation des calculs posait problème. J'ai donc décidé de réécrire une méthode RK1, beaucoup plus simple, afin d'identifier plus facilement l'origine de l'erreur.

## 3. Réécriture d'une méthode RK1 pour identifier l'erreur

Pour mieux comprendre l'origine du problème, j'ai décidé de repartir d'une méthode beaucoup plus simple : une méthode de Runge-Kutta d'ordre 1, autrement dit la méthode d'Euler explicite.

J'ai donc écrit un nouveau programme, `RK1.py`. Cependant, celui-ci présentait exactement le même comportement problématique que mes premières implémentations.

Malgré ce comportement incorrect, j'ai tout de même eu une première intuition concernant l'origine du problème : avant de faire évoluer le système de l'étape $n$ à l'étape $n+1$, je devais d'abord calculer et stocker les accélérations de l'ensemble des corps. J'ai donc introduit une liste `accel` destinée à contenir les accélérations calculées pour chaque corps. Cela devait me permettre de disposer de toutes les accélérations nécessaires avant de modifier l'état du système à l'étape suivante.

J'ai alors entrepris de déboguer le programme. J'ai conservé dans le fichier les différentes instructions d'affichage (`print`) qui m'ont permis de suivre les calculs et d'identifier l'origine de l'erreur.

Le commentaire situé à la ligne 62, *« The bug was present here »*, désigne précisément l'instruction à l'origine du problème.

### Origine de l'erreur

L'erreur venait de la manière dont je calculais la dérivée associée à chaque corps.

Lors du calcul de la dérivée d'un corps donné, je parcourais les autres corps afin de sommer leurs contributions gravitationnelles. Cependant, dans cette opération, j'ajoutais également sa propre vitesse à chaque itération.

Autrement dit, la vitesse du corps étudié était ajoutée autant de fois qu'il y avait de corps parcourus, alors qu'elle ne devait apparaître qu'une seule fois dans la dérivée. Seules les contributions gravitationnelles des autres corps devaient être accumulées dans le calcul de son accélération.

Cette erreur expliquait le comportement incorrect observé dans le RK1. J'ai ensuite décidé de déboguer l'implémentation d'Euler symplectique en utilisant la même méthode, c'est-à-dire en ajoutant des instructions `print` à chaque itération afin de suivre l'évolution des calculs.

C'est en procédant ainsi que j'ai découvert un problème similaire dans l'organisation de mes calculs : je calculais $v_{n+1}$ pour un corps donné, puis j'essayais immédiatement de calculer $x_{n+1}$ pour ce même corps, sans avoir préalablement calculé $v_{n+1}$ pour l'ensemble des autres corps du système.

C'est à ce moment-là que j'ai enfin compris la remarque précédente concernant mon implémentation du RK4 : je ne respectais pas la séparation entre les différentes étapes de calcul. Cette fois, j'ai pu constater concrètement pourquoi il était nécessaire de terminer le calcul d'une étape pour tous les corps avant de passer à la suivante.

## 4. Reprise de l'implémentation d'[Euler symplectique](https://en.wikipedia.org/wiki/Semi-implicit_Euler_method)

Après avoir identifié cette erreur, j'ai commencé à reprendre l'implémentation de la méthode d'Euler symplectique.

Je me suis notamment rendu compte que je devais respecter l'ordre des calculs pour l'ensemble des corps.

Pour cette méthode, je dois d'abord calculer les nouvelles vitesses de tous les corps à partir des accélérations évaluées à leurs positions actuelles :

$$
v_{n+1}=v_n+g(t,x_n)\Delta t
$$

avec :

$$
\frac{dv}{dt}=g(t,x)
$$

Une fois toutes les nouvelles vitesses calculées, je peux déterminer les nouvelles positions :

$$
x_{n+1}=x_n+v_{n+1}\Delta t
$$

avec :

$$
\frac{dx}{dt}=v
$$

Il est donc nécessaire de séparer ces deux étapes : je dois d'abord mettre à jour les vitesses de tous les corps, puis utiliser ces nouvelles vitesses pour calculer leurs positions.

Cette réflexion vient notamment du commentaire reçu sur Stack Exchange concernant mon implémentation du RK4. Le problème de cette dernière était que je ne terminais pas le calcul d'une étape intermédiaire pour l'ensemble des corps avant de passer à la suivante.

J'ai compris qu'il fallait terminer une étape pour l'ensemble des corps avant de passer à la suivante.

Cette logique est relativement simple à appliquer à Euler symplectique, qui ne nécessite que deux étapes successives : le calcul des vitesses, puis celui des positions. Elle est en revanche plus délicate à mettre en œuvre dans RK4, qui comporte quatre étapes intermédiaires.

La mise en place correcte de cette organisation des calculs constitue mon principal objectif pour le 22 décembre.

## 5. Prochaine étape : [Velocity Verlet](https://en.wikipedia.org/wiki/Verlet_integration)

Si je parviens à corriger correctement l'implémentation d'Euler symplectique, je souhaite passer ensuite à la méthode Velocity Verlet.

Cette méthode repose également sur une succession de calculs effectués en plusieurs étapes.

Je dois d'abord calculer les nouvelles positions de tous les corps :

$$
x_{n+1}=x_n+v_n\Delta t+\frac{a_n}{2}\Delta t^2
$$

où :

$$
a_n=f(t,x_n)
$$

Je peux ensuite évaluer les nouvelles accélérations à partir des nouvelles positions :

$$
a_{n+1}=f(t,x_{n+1})
$$

Enfin, je calcule les nouvelles vitesses :

$$
v_{n+1}=v_n+\frac{a_n+a_{n+1}}{2}\Delta t
$$

Comme pour Euler symplectique, je devrai veiller à effectuer chaque étape pour l'ensemble des corps avant de passer à la suivante.

L'objectif est donc de terminer la correction d'Euler symplectique, puis de développer une implémentation correcte de Velocity Verlet avant de revenir aux méthodes de Runge-Kutta.

****

****

**22 décembre 2026 — 13h30**

## Réimplémentation et correction de l'algorithme d'Euler symplectique

L'implémentation de RK1 réalisée hier, bien que correcte, me laisse tout de même un peu insatisfait. En effet, l'introduction d'une liste `accel` pour stocker l'accélération de chaque corps à l'étape actuelle $n$, avant de passer à la mise à jour de l'étape suivante $n+1$, me gêne.

Aujourd'hui, je devais déboguer le code `symplectic_euler.py` du 20 décembre. Pour ce faire, j'ai imaginé sur papier l'algorithme suivant :

```python
for i in range(N-1):

        # updating v_{n+1} with x_n for all bodies
        for j in range(len(pvs)):
            pvs[j][2:, i+1] = pvs[j][2:, i]
            for k in range(len(pvs)):
                if k != j:
                    pvs[j][2:, i+1] += g((i, k), pvs[j][:2, i])*h

        # updating v_{n+1} with x_n for all bodies
        for j in range(len(pvs)):
            pvs[j][:2, i+1] = pvs[j][:2, i]
            for k in range(len(pvs)):
                if k != j:
                    pvs[j][:2, i+1] += f((i, k), pvs[j][2:, i+1])*h
```

Conceptuellement, je voulais d'abord mettre à jour les $v_{n+1}$ de tous les corps, puis utiliser ces nouvelles vitesses pour mettre à jour les $x_{n+1}$. À première vue, cela semblait fonctionner, mais c'est lors de la mise à jour des $x_{n+1}$ que le problème apparaît : je répète inutilement une sommation des vitesses $v_n$ des autres corps $k$.

La version finale ressemble donc à celle-ci :

```python
for i in range(N-1):

        # updating v_{n+1} with x_n for all bodies
        for j in range(len(pvs)):
            pvs[j][2:, i+1] = pvs[j][2:, i]
            for k in range(len(pvs)):
                if k != j:
                    pvs[j][2:, i+1] += g((i, k), pvs[j][:2, i])*h

        # updating x_{n+1} with v_{n+1}
        for j in range(len(pvs)):
            pvs[j][:2, i+1] = pvs[j][:2, i] + f((i, k), pvs[j][2:, i+1])*h
```

On s'en sort sans avoir à introduite une liste `accel` ou autre.

<a href="https://stackexchange.com/users/46702143/omar-osman-mahamoud"><img src="https://stackexchange.com/users/flair/46702143.png" width="208" height="58" alt="profile for Omar Osman Mahamoud on Stack Exchange, a network of free, community-driven Q&amp;A sites" title="profile for Omar Osman Mahamoud on Stack Exchange, a network of free, community-driven Q&amp;A sites" /></a>
import owlready2.reasoning as reasoning
reasoning.JAVA_MEMORY = 512
from owlready2 import *

# Chargement de l'ontologie OWL locale située dans le même dossier
onto = get_ontology("./catastrophes.owl").load()

# Affichage des éléments de l'ontologie
print("Classes présentes :", list(onto.classes()))
print("Propriétés objets :", list(onto.object_properties()))
print("Individus présents :", list(onto.individuals()))

with onto:
# Récupération ou déclaration des classes et propriétés de l'ontologie
 class Evenement(Thing): pass
 class Catastrophe(Evenement): pass
 class Dommage(Thing): pass
 class DommageMateriel(Dommage): pass
 class DommageNature(Dommage): pass

 class CatastropheNaturelle(Catastrophe): pass
 class CatastropheTechnologique(Catastrophe): pass
 class Seisme(CatastropheNaturelle): pass
 class Inondation(CatastropheNaturelle): pass
 class AccidentNucleaire(CatastropheTechnologique): pass

 class entraine(ObjectProperty, TransitiveProperty):
  domain = [Evenement]
 range = [Thing]

 class provoque(entraine):
     pass
 with onto:
   # Une catastrophe majeure est une catastrophe qui provoque au moins un dommage à la nature
   class CatastropheMajeure(Catastrophe):
    equivalent_to = [Catastrophe & provoque.some(DommageNature)]

 # Disjonction entre catastrophes naturelles et technologiques
   AllDisjoint([CatastropheNaturelle, CatastropheTechnologique])

 # Un accident nucléaire ne provoque jamais de dommage à la nature
   AccidentNucleaire.is_a.append(Not(provoque.some(DommageNature)))
with onto:
 degat_foret = DommageNature("degat_foret")
 seisme_boumerdes = Seisme("seisme_boumerdes")
 seisme_boumerdes.provoque.append(degat_foret)

 tchernobyl = AccidentNucleaire("tchernobyl")

 # Lancement du raisonneur HermiT
 sync_reasoner()

 print("Types inférés pour seisme_boumerdes :", seisme_boumerdes.is_a)
 print("Relations entraine inférées :", seisme_boumerdes.entraine)


with onto:
    tchernobyl.provoque.append(degat_foret)

try:
    with onto:
        sync_reasoner()
except OwlReadyInconsistentOntologyError as e:
        print("Incohérence détectée par le raisonneur :", e)

 # Retrait de l'assertion incohérente et sauvegarde dans un nouveau fichier .owl
tchernobyl.provoque.remove(degat_foret)
onto.save(file="./catastrophes_enrichie.owl", format="rdfxml")
print("Ontologie sauvegardée dans catastrophes_enrichie.owl")
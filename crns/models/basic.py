class ChemicalReactionNetwork():
    def __init__(self, species=[], reactions=[]):
        self.species = species
        self.reactions = reactions
    
    def getSpecies(self):
        return self.species

    def getReactions(self):
        return self.reactions
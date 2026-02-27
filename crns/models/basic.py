class ChemicalReactionNetwork():
    def __init__(self, species=[], reactions=[]):
        # check if species list is actually list type
        if not type(species) is list:
            raise ValueError('Species param is not of type list')
        # check if reactions list is actually list type
        if not type(reactions) is list:
            raise ValueError('Reactions param is not of type list')
        # check if all species in species list are actually chars
        if not all(type(s) is str for s in species):
            raise ValueError('Species list does not fully consist of type str')
        # check if all reactions in reaction list are actually lists of ints
        if not (
            # is every entry in reactions a list?
            all(type(r) is list for r in reactions) and
            # is every list in reaction a list of lists?
            all(type(r) is list for reaction in reactions for r in reaction) and
            # is every list of list in reaction a list of list of ints?
            all(type(s) is int for reaction in reactions for r in reaction for s in r)
        ):
            raise ValueError('Reaction list does not fully consist of type list of list of ints')
        # check if all reactions contain exactly reactant and product lists
        if not all(len(r) == 2 for r in reactions):
            raise ValueError('Reaction does not contain exactly two lists')
        # check if length of all reactants and products list is equal to length of species list
        if not all(len(species) == len(r[0]) == len(r[1]) for r in reactions):
            raise ValueError('Inequivalent lengths between species lists and reactants/products list')

        self.species = species
        self.reactions = reactions
    
    def getSpecies(self):
        return self.species

    def getReactions(self):
        return self.reactions
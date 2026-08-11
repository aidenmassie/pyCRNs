from .basic import *

class InhibitoryChemicalReactionNetwork(ChemicalReactionNetwork):
    # initializes an inhibitory CRN model
    def __init__(self, species=[], reactions=[], inhibitors={}):
        # initialize species and reactions from basic model constructor
        super().__init__(species,reactions)

        # check if inhibitor dictionary is actually dictionary type
        if not type(inhibitors) is dict:
            raise ValueError("Given inhibitors parameter '{}' is not of type dictionary".format(inhibitors))
        # check if all steps in step list are actually of step format
        try:
            # probably need to use keys to access dictionary items like in lists...
            for i in inhibitors.keys():
                self.isInhibitor(i, inhibitors[i], species, reactions)
        except ValueError as e:
            raise ValueError('While initializing CRN: {}'.format(e))
        self.inhibitors = inhibitors

    # checks if a given inhibitor follows the inhibitor format
    def isInhibitor(self, inhibited_reaction, inhibitor_species, species, reactions):
        # check if inhibitor key is actually tuple of tuple of ints
        if (not (
            type(inhibited_reaction) is tuple and
            # is every list in reaction a list of lists?
            all(type(r) is tuple for r in inhibited_reaction) and
            # is every list of list in reaction a list of list of ints?
            all(type(s) is int for r in inhibited_reaction for s in r)
        )
        or
        not (
            type(inhibitor_species) is list and 
            # is every entry in the inhibitor key a string?
            all(type(s) is str for s in inhibitor_species)
        )):
            raise ValueError("'{}:{}' is not of type dict with tuple of tuples of ints for keys and list of species for values".format(inhibited_reaction,inhibitor_species))

        # check if inhibited reaction is actually in reaction list
        inhibited_reaction = [list(r) for r in inhibited_reaction]
        if not inhibited_reaction in reactions:
            raise ValueError("'{}' is not found in reaction list".format(inhibited_reaction))

        # check if inhibitor species are actually in species list
        for s in inhibitor_species:
            if not s in species:
                raise ValueError("'{}' is not found in species list".format(s))

    # returns an inhibitory CRN model's inhibitor mapping
    def getInhibitors(self):
        return self.inhibitors

    # adds an inhibitor to an inhibitory CRN model's inhibitor dict
    def addInhibitor(self, reaction, species):

        reaction_tuple = tuple(tuple(r) for r in reaction)
        # check if inhibitor is actually inhibitor
        try:
            self.isInhibitor(reaction_tuple, species, self.species, self.reactions)
        except ValueError as e:
            raise ValueError('While adding inhibitor: {}'.format(e))

        # check if inhibitor is already in inhibitor dict
        if reaction_tuple in self.inhibitors:
            if not self.inhibitors[reaction_tuple] == species:
                list_union = [s for s in self.inhibitors[reaction_tuple]] + [s for s in species]
                # Credit to sth for this code.
                list_true_union = list(set().union(*list_union))
                list_true_union.sort()

                self.inhibitors[reaction_tuple] = list_true_union
                
            else:
                raise ValueError('Inhibitor is already in inhibitor dict')
        else:
            self.inhibitors[reaction_tuple] = species
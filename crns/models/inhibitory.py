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
                self.isInhibitor(i, inhibitors, species, reactions)
        except ValueError as e:
            raise ValueError('While initializing CRN: {}'.format(e))
        self.inhibitors = inhibitors

    # checks if a given inhibitor follows the inhibitor format
    def isInhibitor(self, inhibitor, inhibitors, species, reactions):
        # check if inhibitor key is actually tuple of tuple of ints
        if (not (
            type(inhibitor) is tuple and
            # is every list in reaction a list of lists?
            all(type(r) is tuple for r in inhibitor) and
            # is every list of list in reaction a list of list of ints?
            all(type(s) is int for r in inhibitor for s in r)
        )
        or
        not (
            type(inhibitors[inhibitor]) is list and 
            # is every entry in the inhibitor key a string?
            all(type(s) is str for s in inhibitors[inhibitor])
        )):
            raise ValueError("'{}:{}' is not of type dict with tuple of tuples of ints for keys and list of species for values".format(inhibitor,inhibitors[inhibitor]))

        # check if inhibited reaction is actually in reaction list
        inhibited_reaction = [list(r) for r in inhibitor]
        if not inhibited_reaction in reactions:
            raise ValueError("'{}' is not found in reaction list".format(inhibited_reaction))

        # check if inhibitor species are actually in species list
        for s in inhibitors[inhibitor]:
            if not s in species:
                raise ValueError("'{}' is not found in species list".format(s))
            

    # returns an inhibitory CRN model's inhibitor mapping
    def getInhibitors(self):
        return self.inhibitors
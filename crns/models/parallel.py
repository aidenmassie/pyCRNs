from .basic import *

# Since the difference in the parallel models really only extends to how they apply reactions, I feel it's fair game to include all of them in one file.

class SingleInstructionParallelChemicalReactionNetwork(ChemicalReactionNetwork):
    # initializes a SI parallel CRN model
    def __init__(self, species=[], reactions=[]):
        # initialize species and reactions from basic model constructor
        super().__init__(species,reactions)

    # checks if a given reaction set of a SI parallel CRN is applicable under SI parallel dynamics to a given configuration
    def isReactionApplicable(self, reactions, configuration):
        # check if reactions list is actually list type
        if not type(reactions) is list:
            raise ValueError("Given reactions parameter '{}' is not of type list".format(reactions))
        # check if all reactions in reaction list are actually of reaction format
        try:
            for r in reactions:
                self.isReaction(r, self.species)
        except ValueError as e:
            raise ValueError('While determining reaction applicability: {}'.format(e))
        # check if reactions parameter is empty
        if not reactions:
            raise ValueError('Reactions param is empty')
        # check if reactions parameter does not contain the same reaction for all entries
        if not all(r == reactions[0] for r in reactions):
            raise ValueError('Reactions param does not consist of the same reactions')

        reaction_copy = reactions[0].copy()
        reactions_copy = reactions.copy()

        while reactions_copy:
            if not super().isReactionApplicable(reaction_copy, configuration):
                return False
            parallel_application = [p - r for r,p in zip(reaction_copy[0], reaction_copy[1])]
            configuration = [c + a for c,a in zip(configuration, parallel_application)]
            reactions_copy.pop()

        if super().isReactionApplicable(reaction_copy, configuration):
            return False

        return True

class MultipleInstructionParallelChemicalReactionNetwork(ChemicalReactionNetwork):
    # initializes a MI parallel CRN model
    def __init__(self, species=[], reactions=[]):
        # initialize species and reactions from basic model constructor
        super().__init__(species,reactions)

class UniqueInstructionParallelChemicalReactionNetwork(ChemicalReactionNetwork):
    # initializes a UI parallel CRN model
    def __init__(self, species=[], reactions=[]):
        # initialize species and reactions from basic model constructor
        super().__init__(species,reactions)
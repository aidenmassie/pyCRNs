# The parallel CRN classes file

from .basic import ChemicalReactionNetwork

# Since the difference in the parallel models really only extends to how they apply reactions, I feel it's fair game to include all of them in one file.

class SingleInstructionParallelChemicalReactionNetwork(ChemicalReactionNetwork):
    '''
    A class representing the single-instructiom parallel CRN model.
    
    Attributes:
        species (list[str]) : The species list.
        reactions (list[list[list[int]]]) : The reaction list.
    '''

    def isReactionApplicable(self, reactions, configuration):
        '''
        Checks if a reaction can be applied to a configuration over a basic CRN instance.

        Parameters:
            reaction (list[list[list[int]]]) : The SI-parallel reaction set to check for application.
            configuration (list[int]) : The configuration.

        Returns:
            bool : If the reaction can be applied to the configuration.
        '''

        # check if reactions parameter is empty
        if not reactions:
            return False
        # check if reactions parameter does not contain the same reaction for all entries
        if not all(r == reactions[0] for r in reactions):
            return False

        try:
            net_reaction = reactions[0].copy()

            for i, r in enumerate(net_reaction):
                for j, s in enumerate(r):
                    net_reaction[i][j] *= len(reactions)

            for idx, s in enumerate(configuration):
                if s < net_reaction[0][idx]:
                    return False
    
            parallel_application = [p - r for r,p in zip(reactions[0][0], reactions[0][1])]
            configuration = [c + a for c,a in zip(configuration, parallel_application)]

            if super().isReactionApplicable(reactions[0], configuration):
                return False

            return True
        except:
            return False
# The basic CRN class file

class ChemicalReactionNetwork():
    '''
    A class representing the basic CRN model.
    
    Attributes:
        species (list[str]) : The species list.
        reactions (list[list[list[int]]]) : The reaction list.
    '''

    def __init__(self, species = [], reactions = []):
        '''
        Initializes a new basic CRN instance.

        Parameters:
            species (list[str]) : The species list.
            reactions (list[list[list[int]]]) : The reaction list.

        Returns:
            None :
        '''

        # convert all of species list to string as safe-checking measure
        self.species = [ str(s) for s in species]
        self.reactions = reactions

    def getSpecies(self):
        '''
        Returns the species list of a basic CRN instance.

        Returns:
            list[str] : The species list.
        '''

        return self.species

    def getReactions(self):
        '''
        Returns the reaction list of a basic CRN instance.

        Returns:
            list[list[int]] : The reaction list.
        '''

        return self.reactions

    def addSpecies(self, species):
        '''
        Adds a new species to the species list of a basic CRN instance.

        Parameters:
            species (str) : The new species to be added.

        Returns:
            bool : If the species was successfully added.
        '''

        # convert species parameter to string as safe-checking measure
        species = str(species)

        # if species is already in species set, halt addition immediately
        if species in self.species:
            print('{} is already in species set!'.format(species))
            return False

        # add species to species set
        self.species.append(species)
        self.species.sort()
        idx = self.species.index(species)

        # add index for new species to all reactions
        for reaction in self.reactions:
            for i in range(2):
                reaction[i].insert(idx,0)

        return True

    def addReaction(self, reaction):
        '''
        Adds a new reaction to the reaction list of a basic CRN instance.

        Parameters:
            reaction (list[list[int]]) : The new reaction to be added.

        Returns:
            bool : If the reaction was successfully added.
        '''

        # if reaction is already in reaction set, halt addition immediately
        if reaction in self.reactions:
            print('{} is already in reaction set!'.format(reaction))
            return False

        # add reaction to reaction set
        self.reactions.append(reaction)
        self.reactions.sort()

        return True

    def deleteSpecies(self, species):
        '''
        Deletes an existing species from the species list of a basic CRN instance.

        Parameters:
            species (str) : The species to be deleted.

        Returns:
            bool : If the species was successfully deleted.
        '''

        # convert species parameter to string as safe-checking measure
        species = str(species)

        # if species is already in species set, halt deletion immediately
        if not species in self.species:
            print('{} is not in species set!'.format(species))
            return False

        # Remove species from species set
        idx = self.species.index(species)
        self.species.pop(idx)

        # Remove species from all reactions
        for reaction in self.reactions:
            for i in range(2):
                reaction[i].pop(idx)

        return True
    
    def deleteReaction(self, reaction):
        '''
        Deletes an existing reaction from the reaction list of a basic CRN instance.

        Parameters:
            reaction (list[list[int]]) : The reaction to be deleted.

        Returns:
            bool : If the reaction was successfully deleted.
        '''

        # if reaction is already in reaction set, halt deletion immediately
        if not reaction in self.reactions:
            print('{} is not in reaction set!'.format(reaction))
            return False

        # remove reaction from reaction set
        idx = self.reactions.index(reaction)
        self.reactions.pop(idx)

        return True

    def isReactionApplicable(self, reaction, configuration):
        '''
        Checks if a reaction can be applied to a configuration over a basic CRN instance.

        Parameters:
            reaction (list[list[int]]) : The reaction to check for application.
            configuration (list[int]) : The configuration.

        Returns:
            bool : If the reaction can be applied to the configuration.
        '''

        try:
            for idx, s in enumerate(configuration):
                if s < reaction[0][idx]:
                    return False
        except:
            # if we get error in checking applicability, handle it here
            print('An error arose when checking applicability!')
            return False

        return True

    def applyReaction(self, reaction, configuration):
        '''
        Applies a reacton to a configuration over a basic CRN instance.

        Parameters:
            reaction (list[list[int]]) : The reaction to apply.
            configuration (list[int]) : The configuration.

        Returns:
            bool : If the reaction was applied to the configuration.
        '''

        # can we apply reaction in the first place?
        if self.isReactionApplicable(reaction,configuration):
            try:
                # calculate the net change in species count from applying the reaction
                species_change = [p - r for (r,p) in zip(reaction[0],reaction[1])]
                # apply the change to the configuration
                new_config = [c + s for (c,s) in zip(configuration, species_change)]
                return new_config
            # isReactionApplicable will likely already take care of any issues, but have error-checking here just in case
            except:
                print('An error arose when applying reaction!')
                return configuration
        # if not, just return the original config here
        else:
            return configuration

    def reactionNotation(self, reaction):
        '''
        Generates the reaction notation of a reaction.

        Parameters:
            reaction (list[list[int]]) : The reaction.

        Returns:
            str : The chemical reaction notation of the reaction.
        '''

        try:
            sets = []

            for i in range(2):
                first = True
                # default to '0' in case no reactants/products are used
                set = '0'
                for j, s in enumerate(reaction[i]):
                    if s > 0:
                        # we found a reactant/product, drop the '0'!
                        if set == '0':
                            set = ''
                        # here, we generate the following symbols:
                        # 1) the plus sign for all species, except the first one
                        # 2) the count of the species, except if the count is 1
                        # 3) the species itself
                        set += '{}{}{}'.format('' if first else ' + ', '' if s == 1 else s, self.species[j])

                        if first:
                            first = not first 
                sets.append(set)

            string = sets[0] + ' -> ' + sets[1]
            return string
        except:
            print('An error arose when writing reaction notation!')
            return ''
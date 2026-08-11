# A class for creating basic Chemical Reaction Network (CRN) objects.

class ChemicalReactionNetwork():
    # Initializes a basic CRN model
    def __init__(self, species = [], reactions = []):
        """Creates a new CRN instance.

        Keyword arguments:
        species -- the species list of the CRN (e.g. ['A', 'B', 'C'])
        reactions -- the reaction list of the CRN (e.g. [[1, 1, 0], [0, 0, 1]])
        """

        self.species = [ str(s) for s in species]
        self.reactions = reactions

    def getSpecies(self):
        """Returns the species list of a CRN instance."""
        return self.species

    def getReactions(self):
        """Returns the reaction list of a CRN instance."""
        return self.reactions

    def addSpecies(self, species) -> bool:
        """Adds a new species to a CRN instance's species list. Returns if the species addition was successful.

        Keyword arguments:
        species -- the new species to be added
        """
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

    def addReaction(self, reaction) -> bool:
        """Adds a new reaction to a CRN instance's reaction list. Returns if the reaction addition was successful.

        Keyword arguments:
        reaction -- the new reaction to be added
        """
        # if reaction is already in reaction set, halt addition immediately
        if reaction in self.reactions:
            print('{} is already in reaction set!'.format(reaction))
            return False

        # add reaction to reaction set
        self.reactions.append(reaction)
        self.reactions.sort()

        return True

    def deleteSpecies(self, species):
        """Deletes a species from a CRN instace's species list. Returns if the species deletion was successful.

        Keyword arguments:
        species -- the species to be deleted
        """
        # convert species parameter to string as safe-checking measure
        species = str(species)

        try:
            # Remove species from species set
            idx = self.species.index(species)
            self.species.pop(idx)

            # Remove species from all reactions
            for reaction in self.reactions:
                for i in range(2):
                    reaction[i].pop(idx)

            return True
        except:
            # if we get error in deletion process, handle it here
            print('{} is not in species set!'.format(species))
            return False
    
    def deleteReaction(self, reaction):
        """Deletes a reaction from a CRN object's reaction list. Returns if the reaction deletion was successful.

        Keyword arguments:
        reaction -- the reaction to be deleted
        """

        try:
            # remove reaction from reaction set
            idx = self.reactions.index(reaction)
            self.reactions.pop(idx)

            return True
        except:
            # if we get error in deletion process, handle it here
            print('{} is not in reaction set!'.format(reaction))
            return False

    def isReactionApplicable(self, reaction, configuration):
        """Returns if a reaction from a CRN object's reaction list can be applied to a configuration of the CRN. Returns False if an error arises.

        Keyword arguments:
        reaction -- the reaction to be tested on appliciability
        configuration -- the configuration of the CRN
        """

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
        """Returns the the resulting configuration from applying a reaction from a CRN object's reaction list to a configuration. Returns the given configuration if the reaction cannot be applied.

        Keyword arguments:
        reaction -- the reaction to be applied
        configuration -- the configuration of the CRN
        """

        # can we apply reaction in the first place?
        if self.isReactionApplicable(reaction,configuration):
            try:
                # calculate the net change in species count from applying the reaction
                species_change = [p - r for (r,p) in zip(reaction[0],reaction[1])]
                # apply the change to the configuration
                new_config = [c + s for (c,s) in zip(configuration, species_change)]
            except:
                print('An error arose when applying reaction!')
                return configuration
            return new_config
        else:
            return configuration

    def reactionNotation(self, reaction):
        """Returns a string of a reaction from a CRN object's reaction list depicted under chemical reaction notation. Returns the empty string if an error arises.

        Keyword arguments:
        reaction -- the reaction to be depicted under chemical reaction notation
        """
    
        sets = []

        try:
            for i in range(2):
                first = True
                set = '0'
                for j, s in enumerate(reaction[i]):
                    if s > 0:
                        if set == '0':
                            set = ''
                        set += '{}{}{}'.format('' if first else ' + ', '' if s == 1 else s, self.species[j])

                        if first:
                            first = not first 
                sets.append(set)

            string = sets[0] + ' -> ' + sets[1]
            return string
        except:
            return ''
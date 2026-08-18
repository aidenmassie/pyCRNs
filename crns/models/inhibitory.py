# The inhibitory CRN class file

from .basic import ChemicalReactionNetwork

class InhibitoryChemicalReactionNetwork(ChemicalReactionNetwork):
    '''
    A class representing the inhibitory CRN model.
    
    Attributes:
        species (list[str]) : The species list.
        reactions (list[list[list[int]]]) : The reaction list.
        inhibitors (dict[tuple]) : The inhibitor list
    '''

    def __init__(self, species=[], reactions=[], inhibitors={}):
        '''
        Initializes a new inhibitory CRN instance.

        Parameters:
            species (list[str]) : The species list.
            reactions (list[list[list[int]]]) : The reaction list.
            inhibitors (dict[tuple]) : The inhibitor list

        Returns:
            None :
        '''

        # initialize species and reactions from basic model constructor
        super().__init__(species,reactions)

        self.inhibitors = inhibitors

    def getInhibitors(self):
        '''
        Returns the inhibitor list of a inhibitory CRN instance.

        Returns:
            dict[tuple] : The inhibitor list.
        '''

        return self.inhibitors

    # we need to override addSpecies to handle changing inhibitors from species addition
    def addSpecies(self, species):
        '''
        Adds a new species to the species list of an inhibitory CRN instance.

        Parameters:
            species (str) : The new species to be added.

        Returns:
            bool : If the species was successfully added.
        '''

        # convert species parameter to string as safe-checking measure
        species = str(species)

        # call overridden addSpecies first
        wasAdded = super().addSpecies(species)

        if wasAdded:
            idx = self.species.index(species)

            # here, all we need to worry about regarding inhibitors is just adding the species to the reaction keys
            # add index for new species to all inhibitors
            for reaction in list(self.inhibitors.keys()).copy():
                # convert the reaction tuple to a list
                reaction_list = list(list(r) for r in reaction)
                # get the inhibitor list
                species_list = self.inhibitors[reaction]

                # remove the original reaction key
                self.inhibitors.pop(reaction)
                # and create the updated reaction key
                for i in range(2):
                    reaction_list[i].insert(idx,0)
                # convert the key into a tuple
                reaction_tuple = tuple(tuple(r) for r in reaction_list)
                # add the updated relationship to inhibitors
                self.inhibitors[reaction_tuple] = species_list

            return True
        return False

    def addInhibitor(self, reaction, species):
        '''
        Adds an inhibitor relationship to the inhibitor list of a inhibitory CRN instance.

        Parameters:
            reaction (list[list[int]]) : The reaction to be added as part of the inhibitor relationship.
            species (list[str]) : The list of species to be added as part of the inhibitor relationship.

        Returns:
            bool : If the inhibitor relationship was successfully added.
        '''
        try:
            # first convert reaction list to tuple
            reaction_tuple = tuple(tuple(r) for r in reaction)

            # check if inhibitor is already in inhibitor dict
            if reaction_tuple in self.inhibitors:
                # if so, is the species identical
                if not self.inhibitors[reaction_tuple] == species:
                    list_union = [s for s in self.inhibitors[reaction_tuple]] + [s for s in species]
                    # Credit to sth for this code.
                    list_true_union = list(set().union(*list_union))
                    list_true_union.sort()

                    self.inhibitors[reaction_tuple] = list_true_union

                    return True
                else:
                    return False
            else:
                self.inhibitors[reaction_tuple] = species
                return True
        except:
            return False

    # again, we need to override deleteSpecies to change inhibitors
    def deleteSpecies(self, species):
        '''
        Deletes an existing species from the species list of an inhibitory CRN instance.

        Parameters:
            species (str) : The species to be deleted.

        Returns:
            bool : If the species was successfully deleted.
        '''

        # convert species parameter to string as safe-checking measure
        species = str(species)
        species_copy = self.species.copy()

        wasDeleted = super().deleteSpecies(species)

        if wasDeleted:
            idx = species_copy.index(species)

            # here, we need to worry about two scenarios 
            # removing the species can just only affect the reaction key or species value; the relationship itself remains
            # removing the species removes the entire value; the relationship needs to be removed then
            for reaction in list(self.inhibitors.keys()).copy():
                reaction_list = list(list(r) for r in reaction)
                species_list = self.inhibitors[reaction]

                self.inhibitors.pop(reaction)
                # does the inhibitory relationship only contain the deleted species?
                if not (species in species_list and len(species_list) == 1):
                    for i in range(2):
                        reaction_list[i].pop(idx)
                    reaction_tuple = tuple(tuple(r) for r in reaction_list)
                    if species in species_list:
                        species_list.pop(species)
                    self.inhibitors[reaction_tuple] = species_list

            return True
        return False

    def deleteReaction(self, reaction):
        '''
        Deletes an existing reaction from the reaction list of an inhibitory CRN instance.

        Parameters:
            reaction (list[list[int]]) : The reaction to be deleted.

        Returns:
            bool : If the reaction was successfully deleted.
        '''

        wasDeleted = super().deleteReaction(reaction)

        if wasDeleted:
            # first convert reaction list to tuple
            reaction_tuple = tuple(tuple(r) for r in reaction)

            # check if inhibitor is already in inhibitor dict
            if reaction_tuple in self.inhibitors:
                self.inhibitors.pop(reaction_tuple)
            return True

        return False

    def isReactionApplicable(self, reaction, configuration):
        '''
        Checks if a reaction can be applied to a configuration over an inhibitory CRN instance.

        Parameters:
            reaction (list[list[int]]) : The reaction to check for application.
            configuration (list[int]) : The configuration.

        Returns:
            bool : If the reaction can be applied to the configuration.
        '''

        # first check if all the reactant species are present
        isApplicable = super().isReactionApplicable(reaction,configuration)

        if isApplicable:
            try:
                # now check if inhibitor species are present
                reaction_tuple = tuple(tuple(r) for r in reaction)
                inhibitor_species = self.inhibitors[reaction_tuple]
                for idx, s in enumerate(configuration):
                    if self.species[idx] in inhibitor_species and s > 0:
                        return False
            except:
                # if we get error in checking applicability, handle it here
                print('An error arose when checking applicability!')
                return False

            return True

        return False
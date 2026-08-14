# The step CRN class file

from .basic import ChemicalReactionNetwork

class StepChemicalReactionNetwork(ChemicalReactionNetwork):
    '''
    A class representing the step CRN model.
    
    Attributes:
        species (list[str]) : The species list.
        reactions (list[list[list[int]]]) : The reaction list.
        steps (list[list[int]]) : The step list
    '''

    def __init__(self, species=[], reactions=[], steps=[]):
        '''
        Initializes a new step CRN instance.

        Parameters:
            species (list[str]) : The species list.
            reactions (list[list[list[int]]]) : The reaction list.
            steps (list[list[int]]) : The step list.

        Returns:
            None :
        '''

        # initialize species and reactions from basic CRN constructor
        super().__init__(species,reactions)

        self.steps = steps

    def getSteps(self):
        '''
        Returns the step list of a step CRN instance.

        Returns:
            list[list[int]] : The steps list.
        '''

        return self.steps

    # we need to override addSpecies to handle changing steps from species addition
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

        # call overridden addSpecies first
        wasAdded = super().addSpecies(species)

        if wasAdded:
            idx = self.species.index(species)

            # add index for new species to all steps
            for step in self.steps:
                step.insert(idx,0)

            return True
        return False

    def addStep(self, step):
        '''
        Adds a step to the step list of a step CRN instance.

        Parameters:
            step (list[int]) : The step to be added.

        Returns:
            bool : If the step was successfully added.
        '''

        # in the step list, we don't need to worry about duplicates or order, so no duplicate checking or sorting here.

        # add step to step set
        self.steps.append(step)

        return True

    # again, we need to override deleteSpecies to change steps
    def deleteSpecies(self, species):
        '''
        Deletes an existing species from the species list of a step CRN instance.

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

            for step in self.steps:
                step.pop(idx)
            return True
        return False

    def deleteStep(self, step, index=0):
        '''
        Deletes an existing step from the step list of a step CRN instance.

        Parameters:
            step (list[int]) : The step to be deleted.
            index (int) : (Optional) The index for the step. Used for cases where there exists multiple instances of the step in the step list.

        Returns:
            bool : If the step was successfully deleted.
        '''

        # if step is already in step set, halt deletion immediately
        if not step in self.steps:
            print('{} is not in step set!'.format(step))
            return False

        # count the number of instances step appears in step list
        count = self.steps.count(step)

        # if more than one instance appears...
        if count > 1:
            if index >= 0 and index < len(self.steps):
                if self.steps[index] == step:
                    self.steps.pop(index)
                else:
                    print('{} is not found at index {} in step set!'.format(step,index))
                    return False
            else:
                print('Index {} is out of range of step set!'.format(index))
                return False
        else:
            # remove step from step set
            idx = self.steps.index(step)
            self.steps.pop(idx)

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

        # here, we can just use the overriden applyReaction
        return super().applyReaction(reaction,configuration[0])

    def changeStep(self, configuration):
        '''
        Applies a step change to a configuration over a basic CRN instance.

        Parameters:
            configuration (list[int]) : The configuration.

        Returns:
            bool : If the step change was applied to the configuration.
        '''

        try:
            # we can first check if the step count in the configuration is out-of-range
            if configuration[1] < 0 or configuration[1] >= len(self.steps):
                print('Step index {} is out of range of step set!'.format(configuration[1]))
                return configuration

            # then check if no reaction can be applied to the configuration
            for reaction in self.reactions:
                if self.isReactionApplicable(reaction, configuration[0]):
                    return configuration

            # apply current step species to configuration
            new_config = [c + s for (c,s) in zip(configuration[0], self.steps[configuration[1]])]

            # return the new configuration as well as an incremented step index
            return [new_config,configuration[1]+1]
        except:
            print('An error arose when applying step change!')
            return configuration
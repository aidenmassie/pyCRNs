from .basic import *

class StepChemicalReactionNetwork(ChemicalReactionNetwork):
    # initializes a step CRN model
    def __init__(self, species=[], reactions=[], steps=[]):
        # initialize species and reactions from basic model constructor
        super().__init__(species,reactions)

        # check if steps list is actually list type
        if not type(steps) is list:
            raise ValueError("Given steps parameter '{}' is not of type list".format(steps))
        # check if all steps in step list are actually of step format
        try:
            for s in steps:
                self.isStep(s, species)
        except ValueError as e:
            raise ValueError('While initializing CRN: {}'.format(e))
        self.steps = steps

    # checks if a given step follows the step format
    def isStep(self, step, species):
        # check if reaction is actually list of list of ints
        if not (
            type(step) is list and
            # is every entry in step an int?
            all(type(s) is int for s in step)
        ):
            raise ValueError("'{}' is not of type list of ints for a step".format(step))
        # check if all reactions contain exactly reactant and product lists
        # check if length of step list is equal to length of species list
        if not len(species) == len(step):
            raise ValueError('Inequivalent lengths between species lists and step list')
        # check if all integers in both reactants and products list are non-negative
        if not all(s >= 0 for s in step):
            raise ValueError('Step contains a negative value') 
        return True

    # returns a step CRN model's step list
    def getSteps(self):
        return self.steps

    # adds a species to a step CRN model's species list
    def addSpecies(self, species):
        super().addSpecies(species)

        self.species.append(species)
        self.species.sort()
        idx = self.species.index(species)

        for step in self.steps:
            step.insert(idx,0)

    # adds a step to a step CRN model's step list
    def addStep(self,step):
        # check if step is actually step
        try:
            self.isStep(step, self.species)
        except ValueError as e:
            raise ValueError('While adding step: {}'.format(e))
        # check if step is already in step set
        if step in self.steps:
            raise ValueError('Step is already in step set')

        self.steps.append(step)
        self.steps.sort()

    # deletes a species from a step CRN model's species list
    def deleteSpecies(self, species):
        species_copy = self.species.copy()

        super().deleteSpecies(species)

        idx = species_copy.index(species)

        for step in self.steps:
            step.pop(idx)
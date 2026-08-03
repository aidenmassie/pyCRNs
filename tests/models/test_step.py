import pytest, re

from crns.models.step import *

class TestDefaultInitialization():
    def test_default_creation(self):
        a = StepChemicalReactionNetwork()
        assert isinstance(a, StepChemicalReactionNetwork)
    
    def test_default_species(self):
        a = StepChemicalReactionNetwork()
        assert a.getSpecies() == []

    def test_default_reactions(self):
        a = StepChemicalReactionNetwork()
        assert a.getReactions() == []
    
    def test_default_steps(self):
        a = StepChemicalReactionNetwork()
        assert a.getSteps() == []

class TestParameterizedInitialization():    
    def test_parameterized_species(self):
        a = StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [[3,2,4]])
        assert a.getSpecies() == ['a','b','c']

    def test_parameterized_reactions(self):
        a = StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [[3,2,4]])
        assert a.getReactions() == [[[1,1,0],[0,0,1]]]

    def test_parameterized_steps(self):
        a = StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [[3,2,4]])
        assert a.getSteps() == [[3,2,4]]

class TestInitializationExceptions():
    def test_incorrect_step_list_type(self):
        with pytest.raises(ValueError, match = "Given steps parameter '12' is not of type list"):
            StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], 12)
        with pytest.raises(ValueError, match = "Given steps parameter 'list' is not of type list"):
            StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], 'list')

    def test_incorrect_step_type(self):
        with pytest.raises(ValueError, match = "While initializing CRN: 'step' is not of type list of ints for a step"):
            StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], ['step'])
        with pytest.raises(ValueError, match = "While initializing CRN: '12' is not of type list of ints for a step"):
            StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [12])
        with pytest.raises(ValueError, match = re.escape("While initializing CRN: '['3', 2, 4]' is not of type list of ints for a step")):
            StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [['3',2,4]])

    def test_inequivalent_step_lengths(self):
        with pytest.raises(ValueError, match = 'While initializing CRN: Inequivalent lengths between species lists and step list'):
            StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [[3,2,4,1]])
    
    def test_invalid_step_configuration(self):
        with pytest.raises(ValueError, match = 'While initializing CRN: Step contains a negative value'):
            StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [[3,2,-4]])

class TestSpeciesAddition():
    def test_species_addition_affects_step(self):
        a = StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [[3,2,4]])
        a.addSpecies('d')
        assert a.getSteps() == [[3,2,4,0]]
    
    def test_species_addition_affects_step_sorting(self):
        a = StepChemicalReactionNetwork(['a','b','d'], [[[1,1,0],[0,0,1]]], [[3,2,4]])
        a.addSpecies('c')
        assert a.getSteps() == [[3,2,0,4]]

    def test_species_addition_exceptions(self):
        a = StepChemicalReactionNetwork(['a','b','d'], [[[1,1,0],[0,0,1]]], [[3,2,4]])
        with pytest.raises(ValueError, match = "While adding species: '12' is not of type str for a species"):
            a.addSpecies(12)
        with pytest.raises(ValueError, match = 'Species is already in species set'):
            a.addSpecies('a')

class TestStepAddition():
    def test_step_addition(self):
        a = StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [[3,2,4]])
        a.addStep([5,10,3])
        assert a.getSteps() == [[3,2,4],[5,10,3]]

    def test_step_addition_sorting(self):
        a = StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [[3,2,4]])
        a.addStep([0,2,5])
        assert a.getSteps() == [[0,2,5],[3,2,4]]

    def test_step_addition_exceptions(self):
            a = StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [[3,2,4]])
            with pytest.raises(ValueError, match = "While adding step: '5' is not of type list of ints for a step"):
                a.addStep(5)
            with pytest.raises(ValueError, match = re.escape("While adding step: '[4, 3, '1']' is not of type list of ints for a step")):
                a.addStep([4,3,'1'])
            with pytest.raises(ValueError, match = 'While adding step: Inequivalent lengths between species lists and step list'):
                a.addStep([0,1,1,0])
            with pytest.raises(ValueError, match = 'While adding step: Step contains a negative value'):
                a.addStep([1,1,-1])
            with pytest.raises(ValueError, match = 'Step is already in step set'):
                a.addStep([3,2,4])

class TestSpeciesDeletion():
    def test_species_deletion_affects_step(self):
        a = StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [[3,2,4]])
        a.deleteSpecies('b')
        assert a.getSpecies() == ['a','c']
        assert a.getSteps() == [[3,4]]
    
    def test_species_deletion_exceptions(self):
        a = StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [[3,2,4]])
        with pytest.raises(ValueError, match = "While deleting species: '12' is not of type str"):
            a.deleteSpecies(12)
        with pytest.raises(ValueError, match = 'Species is not in species set'):
            a.deleteSpecies('d')

if __name__ == "__main__":
    pytest.main()
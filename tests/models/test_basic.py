import pytest

from crns.models.basic import *

class TestDefaultInitialization():
    def test_default_creation(self):
        a = ChemicalReactionNetwork()
        assert isinstance(a, ChemicalReactionNetwork)
    
    def test_default_species(self):
        a = ChemicalReactionNetwork()
        assert a.getSpecies() == []

    def test_default_reactions(self):
        a = ChemicalReactionNetwork()
        assert a.getReactions() == []

class TestParameterizedInitialization():    
    def test_parameterized_species(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])
        assert a.getSpecies() == ['a','b','c']

    def test_parameterized_reactions(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])
        assert a.getReactions() == [[[1,1,0],[0,0,1]]]

class TestInitializationExceptions():
    def test_incorrect_species_list_type(self):
        with pytest.raises(ValueError, match = 'Species param is not of type list'):
            ChemicalReactionNetwork(12, [[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = 'Species param is not of type list'):
            ChemicalReactionNetwork('list', [[[1,1,0],[0,0,1]]])

    def test_incorrect_reactions_list_type(self):
        with pytest.raises(ValueError, match = 'Reactions param is not of type list'):
            ChemicalReactionNetwork(['a','b','c'], 12)
        with pytest.raises(ValueError, match = 'Reactions param is not of type list'):
            ChemicalReactionNetwork(['a','b','c'], 'list')

    def test_incorrect_species_type(self):
        with pytest.raises(ValueError, match = 'Species list does not fully consist of type str'):
            ChemicalReactionNetwork(['a',12,'c'], [[[1,1,0],[0,0,1]]])

    def test_incorrect_reaction_type(self):
        with pytest.raises(ValueError, match = 'Reaction list does not fully consist of type list of list of ints'):
            ChemicalReactionNetwork(['a','b','c'], ['reaction',[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = 'Reaction list does not fully consist of type list of list of ints'):
            ChemicalReactionNetwork(['a','b','c'], [12,[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = 'Reaction list does not fully consist of type list of list of ints'):
            ChemicalReactionNetwork(['a','b','c'], [[[1,'1',0],[0,0,1]]])

    def test_incorrect_reaction_lengths(self):
        with pytest.raises(ValueError, match = 'Reaction does not contain exactly two lists'):
            ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1],[2,3,0]]])

    def test_inequivalent_list_lengths(self):
        with pytest.raises(ValueError, match = 'Inequivalent lengths between species lists and reactants/products list'):
            ChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = 'Inequivalent lengths between species lists and reactants/products list'):
            ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,1]]])
        with pytest.raises(ValueError, match = 'Inequivalent lengths between species lists and reactants/products list'):
            ChemicalReactionNetwork(['a','b','c'], [[[1,1],[0,0,1]]])

class TestSpeciesAddition():
    def test_species_addition(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])
        a.addSpecies('d')
        assert a.getSpecies() == ['a','b','c','d']
        assert a.getReactions() == [[[1,1,0,0],[0,0,1,0]]]

    def test_species_addition_sorting(self):
        a = ChemicalReactionNetwork(['a','b','d'], [[[1,1,0],[0,0,1]]])
        a.addSpecies('c')
        assert a.getSpecies() == ['a','b','c','d']
        assert a.getReactions() == [[[1,1,0,0],[0,0,0,1]]]
    
    def test_species_addition_exceptions(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = 'Species is not of type str'):
            a.addSpecies(12)
        with pytest.raises(ValueError, match = 'Species is already in species set'):
            a.addSpecies('a')

class TestReactionAddition():
    def test_reaction_addition(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])
        a.addReaction([[2,0,1],[4,3,1]])
        assert a.getReactions() == [[[1,1,0],[0,0,1]],[[2,0,1],[4,3,1]]]

    def test_reaction_addition_sorting(self):
        a = ChemicalReactionNetwork(['a','b','d'], [[[1,1,0],[0,0,1]]])
        a.addReaction([[0,1,1],[2,1,0]])
        assert a.getReactions() == [[[0,1,1],[2,1,0]],[[1,1,0,],[0,0,1]]]
    
    def test_species_reaction_exceptions(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = 'Reaction is not of type list'):
            a.addReaction(5)
        with pytest.raises(ValueError, match = 'Reaction does not fully consist of type list of list of ints'):
            a.addReaction([[2,0,1],[4,3,'1']])
        with pytest.raises(ValueError, match = 'Reaction is already in reaction set'):
            a.addReaction([[1,1,0],[0,0,1]])
        with pytest.raises(ValueError, match = 'Reaction does not contain exactly two lists'):
            a.addReaction([[0,1,1],[2,1,0],[3,0,1]])
        with pytest.raises(ValueError, match = 'Inequivalent lengths between species lists and reactants/products list'):
            a.addReaction([[0,1,1,0],[2,1,0]])

if __name__ == "__main__":
    pytest.main()
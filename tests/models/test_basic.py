import pytest, re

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
        with pytest.raises(ValueError, match = "Given species parameter '12' is not of type list"):
            ChemicalReactionNetwork(12, [[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = "Given species parameter 'list' is not of type list"):
            ChemicalReactionNetwork('list', [[[1,1,0],[0,0,1]]])

    def test_incorrect_reactions_list_type(self):
        with pytest.raises(ValueError, match = "Given reactions parameter '12' is not of type list"):
            ChemicalReactionNetwork(['a','b','c'], 12)
        with pytest.raises(ValueError, match = "Given reactions parameter 'list' is not of type list"):
            ChemicalReactionNetwork(['a','b','c'], 'list')

    def test_incorrect_species_type(self):
        with pytest.raises(ValueError, match = "While initializing CRN: '12' is not of type str for a species"):
            ChemicalReactionNetwork(['a',12,'c'], [[[1,1,0],[0,0,1]]])

    def test_incorrect_reaction_type(self):
        with pytest.raises(ValueError, match = "While initializing CRN: 'reaction' is not of type list of list of ints for a reaction"):
            ChemicalReactionNetwork(['a','b','c'], ['reaction',[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = "While initializing CRN: '12' is not of type list of list of ints for a reaction"):
            ChemicalReactionNetwork(['a','b','c'], [12,[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = re.escape("While initializing CRN: '[[1, '1', 0], [0, 0, 1]]' is not of type list of list of ints for a reaction")):
            ChemicalReactionNetwork(['a','b','c'], [[[1,'1',0],[0,0,1]]])

    def test_incorrect_reaction_lengths(self):
        with pytest.raises(ValueError, match = 'While initializing CRN: Reaction does not contain exactly two lists'):
            ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1],[2,3,0]]])

    def test_inequivalent_list_lengths(self):
        with pytest.raises(ValueError, match = 'While initializing CRN: Inequivalent lengths between species lists and reactants/products list'):
            ChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = 'While initializing CRN: Inequivalent lengths between species lists and reactants/products list'):
            ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,1]]])
        with pytest.raises(ValueError, match = 'While initializing CRN: Inequivalent lengths between species lists and reactants/products list'):
            ChemicalReactionNetwork(['a','b','c'], [[[1,1],[0,0,1]]])
    
    def test_invalid_reaction_configuration(self):
        with pytest.raises(ValueError, match = 'While initializing CRN: Reaction contains a negative value'):
            ChemicalReactionNetwork(['a','b','c'], [[[1,1,-1],[0,0,1]]])
        with pytest.raises(ValueError, match = 'While initializing CRN: Reaction contains a negative value'):
            ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[-2,0,1]]])
        with pytest.raises(ValueError, match = 'While initializing CRN: Reaction contains a negative value'):
            ChemicalReactionNetwork(['a','b','c'], [[[1,1,-1],[-2,0,1]]])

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
        with pytest.raises(ValueError, match = "While adding species: '12' is not of type str for a species"):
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
        assert a.getReactions() == [[[0,1,1],[2,1,0]],[[1,1,0],[0,0,1]]]
    
    def test_reaction_addition_exceptions(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = "While adding reaction: '5' is not of type list of list of ints for a reaction"):
            a.addReaction(5)
        with pytest.raises(ValueError, match = re.escape("While adding reaction: '[[2, 0, 1], [4, 3, '1']]' is not of type list of list of ints for a reaction")):
            a.addReaction([[2,0,1],[4,3,'1']])
        with pytest.raises(ValueError, match = 'While adding reaction: Reaction does not contain exactly two lists'):
            a.addReaction([[0,1,1],[2,1,0],[3,0,1]])
        with pytest.raises(ValueError, match = 'While adding reaction: Inequivalent lengths between species lists and reactants/products list'):
            a.addReaction([[0,1,1,0],[2,1,0]])
        with pytest.raises(ValueError, match = 'While adding reaction: Reaction contains a negative value'):
            a.addReaction([[1,1,-1],[0,0,1]])
        with pytest.raises(ValueError, match = 'Reaction is already in reaction set'):
            a.addReaction([[1,1,0],[0,0,1]])

class TestSpeciesDeletion():
    def test_species_deletion(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])
        a.deleteSpecies('b')
        assert a.getSpecies() == ['a','c']
        assert a.getReactions() == [[[1,0],[0,1]]]
    
    def test_species_deletion_exceptions(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = "While deleting species: '12' is not of type str"):
            a.deleteSpecies(12)
        with pytest.raises(ValueError, match = 'Species is not in species set'):
            a.deleteSpecies('d')

class TestReactionDeletion():
    def test_reaction_deletion(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[0,1,1],[2,1,0]],[[1,1,0],[0,0,1]]])
        a.deleteReaction([[0,1,1],[2,1,0]])
        assert a.getReactions() == [[[1,1,0],[0,0,1]]]
    
    def test_species_deletion_exceptions(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[0,1,1],[2,1,0]],[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = "While deleting reaction: '5' is not of type list of list of ints for a reaction"):
            a.deleteReaction(5)
        with pytest.raises(ValueError, match = re.escape("While deleting reaction: '[[2, 0, 1], [4, 3, '1']]' is not of type list of list of ints for a reaction")):
            a.deleteReaction([[2,0,1],[4,3,'1']])
        with pytest.raises(ValueError, match = 'While deleting reaction: Reaction does not contain exactly two lists'):
            a.deleteReaction([[0,1,1],[2,1,0],[3,0,1]])
        with pytest.raises(ValueError, match = 'While deleting reaction: Inequivalent lengths between species lists and reactants/products list'):
            a.deleteReaction([[0,1,1,0],[2,1,0]])
        with pytest.raises(ValueError, match = 'While deleting reaction: Reaction contains a negative value'):
            a.deleteReaction([[1,1,-1],[0,0,1]])
        with pytest.raises(ValueError, match = 'Reaction is not in reaction set'):
            a.deleteReaction([[4,3,2],[5,3,6]])

class TestIsReactionApplicable():
    def test_applicable_reactions(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])
        assert a.isReactionApplicable([[1,1,0],[0,0,1]],[1,1,0]) == True
        assert a.isReactionApplicable([[1,1,0],[0,0,1]],[5,6,1]) == True

    def test_nonapplicable_reactions(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])
        assert a.isReactionApplicable([[1,1,0],[0,0,1]],[0,0,0]) == False
        assert a.isReactionApplicable([[1,1,0],[0,0,1]],[100,0,5]) == False
    
    def test_reaction_applicability(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = re.escape("'[3, 2, -1]' is not a valid configuration")):
            assert a.isReactionApplicable([[1,1,0],[0,0,1]],[3,2,-1])
    
    def test_reaction_applicability_exceptions(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = "While determining reaction applicability: '5' is not of type list of list of ints for a reaction"):
            a.isReactionApplicable(5,[1,1,0])
        with pytest.raises(ValueError, match = re.escape("While determining reaction applicability: '[[2, 0, 1], [4, 3, '1']]' is not of type list of list of ints for a reaction")):
            a.isReactionApplicable([[2,0,1],[4,3,'1']],[1,1,0])
        with pytest.raises(ValueError, match = 'While determining reaction applicability: Reaction does not contain exactly two lists'):
            a.isReactionApplicable([[0,1,1],[2,1,0],[3,0,1]],[1,1,0])
        with pytest.raises(ValueError, match = 'While determining reaction applicability: Inequivalent lengths between species lists and reactants/products list'):
            a.isReactionApplicable([[0,1,1,0],[2,1,0]],[1,1,0])
        with pytest.raises(ValueError, match = 'While determining reaction applicability: Reaction contains a negative value'):
            a.isReactionApplicable([[1,1,-1],[0,0,1]],[1,1,0])
        with pytest.raises(ValueError, match = 'Reaction is not in reaction set'):
            a.isReactionApplicable([[4,3,2],[5,3,6]],[1,1,0])

class TestReactionNotation():
    def test_normal_reaction_notation(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[0,1,1],[2,1,0]],[[1,1,0],[0,0,1]]])
        assert a.reactionNotation([[1,1,0],[0,0,1]]) == 'a + b -> c'
        assert a.reactionNotation([[0,1,1],[2,1,0]]) == 'b + c -> 2a + b'

    def test_autogenesis_reaction_notation(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[0,0,0],[2,1,0]]])
        assert a.reactionNotation([[0,0,0],[2,1,0]]) == '0 -> 2a + b'

    def test_void_reaction_notation(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,0]]])
        assert a.reactionNotation([[1,1,0],[0,0,0]]) == 'a + b -> 0'
    
    def test_reaction_notation(self):
        a = ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])
        with pytest.raises(ValueError, match = "While writing reaction notation: '5' is not of type list of list of ints for a reaction"):
            a.reactionNotation(5)
        with pytest.raises(ValueError, match = re.escape("While writing reaction notation: '[[2, 0, 1], [4, 3, '1']]' is not of type list of list of ints for a reaction")):
            a.reactionNotation([[2,0,1],[4,3,'1']])
        with pytest.raises(ValueError, match = 'While writing reaction notation: Reaction does not contain exactly two lists'):
            a.reactionNotation([[0,1,1],[2,1,0],[3,0,1]])
        with pytest.raises(ValueError, match = 'While writing reaction notation: Inequivalent lengths between species lists and reactants/products list'):
            a.reactionNotation([[0,1,1,0],[2,1,0]])
        with pytest.raises(ValueError, match = 'While writing reaction notation: Reaction contains a negative value'):
            a.reactionNotation([[1,1,-1],[0,0,1]])
        with pytest.raises(ValueError, match = 'Reaction is not in reaction set'):
            a.reactionNotation([[4,3,2],[5,3,6]])

if __name__ == "__main__":
    pytest.main()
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
        a = ChemicalReactionNetwork(['a','b','c'],[[[1,1,0],[0,0,1]]])
        assert a.getSpecies() == ['a','b','c']

    def test_parameterized_reactions(self):
        a = ChemicalReactionNetwork(['a','b','c'],[[[1,1,0],[0,0,1]]])
        assert a.getReactions() == [[[1,1,0],[0,0,1]]]

if __name__ == "__main__":
    pytest.main()
import pytest, re

from crns.models.inhibitory import *

class TestDefaultInitialization():
    def test_default_creation(self):
        a = InhibitoryChemicalReactionNetwork()
        assert isinstance(a, InhibitoryChemicalReactionNetwork)
    
    def test_default_species(self):
        a = InhibitoryChemicalReactionNetwork()
        assert a.getSpecies() == []

    def test_default_reactions(self):
        a = InhibitoryChemicalReactionNetwork()
        assert a.getReactions() == []
    
    def test_default_inhibitors(self):
        a = InhibitoryChemicalReactionNetwork()
        assert a.getInhibitors() == {}

class TestParameterizedInitialization():    
    def test_parameterized_species(self):
        a = InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]]],{((1,1,0,0),(0,0,1,0)):['d']})
        assert a.getSpecies() == ['a','b','c','d']

    def test_parameterized_reactions(self):
        a = InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]]],{((1,1,0,0),(0,0,1,0)):['d']})
        assert a.getReactions() == [[[1,1,0,0],[0,0,1,0]]]

    def test_parameterized_inhibitors(self):
        a = InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]]],{((1,1,0,0),(0,0,1,0)):['d']})
        assert a.getInhibitors() == {((1,1,0,0),(0,0,1,0)):['d']}

class TestInitializationExceptions():
    def test_incorrect_step_list_type(self):
        with pytest.raises(ValueError, match = "Given inhibitors parameter '12' is not of type dictionary"):
            InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]]], 12)
        with pytest.raises(ValueError, match = "Given inhibitors parameter 'dict' is not of type dictionary"):
            InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]]], 'dict')

    def test_incorrect_inhibitor_type(self):
        with pytest.raises(ValueError, match = re.escape("While initializing CRN: 'reaction:['d']' is not of type dict with tuple of tuples of ints for keys and list of species for values")):
            InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]]],{'reaction':['d']})
        with pytest.raises(ValueError, match = re.escape("While initializing CRN: '12:['d']' is not of type dict with tuple of tuples of ints for keys and list of species for values")):
            InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]]],{12:['d']})
        with pytest.raises(ValueError, match = re.escape("While initializing CRN: '((1, '1', 0, 0), (0, 0, 1, 0)):['d']' is not of type dict with tuple of tuples of ints for keys and list of species for values")):
            InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]]],{((1,'1',0,0),(0,0,1,0)):['d']})
        with pytest.raises(ValueError, match = re.escape("While initializing CRN: '((1, 1, 0, 0), (0, 0, 1, 0)):inhibitors' is not of type dict with tuple of tuples of ints for keys and list of species for values")):
            InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]]],{((1,1,0,0),(0,0,1,0)):'inhibitors'})
        with pytest.raises(ValueError, match = re.escape("While initializing CRN: '((1, 1, 0, 0), (0, 0, 1, 0)):12' is not of type dict with tuple of tuples of ints for keys and list of species for values")):
            InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]]],{((1,1,0,0),(0,0,1,0)):12})
        with pytest.raises(ValueError, match = re.escape("While initializing CRN: '((1, 1, 0, 0), (0, 0, 1, 0)):['d', 12]' is not of type dict with tuple of tuples of ints for keys and list of species for values")):
            InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]]],{((1,1,0,0),(0,0,1,0)):['d',12]})

    def test_missing_inhibited_reaction(self):
        with pytest.raises(ValueError, match = re.escape("While initializing CRN: '[[2, 1, 0, 0], [0, 0, 1, 0]]' is not found in reaction list")):
            InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]]],{((2,1,0,0),(0,0,1,0)):['d']})
    def test_missing_inhibitor_species(self):
        with pytest.raises(ValueError, match = re.escape("While initializing CRN: 'e' is not found in species list")):
            InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]]],{((1,1,0,0),(0,0,1,0)):['d','e']})
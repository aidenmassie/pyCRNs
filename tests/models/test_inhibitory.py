import pytest

from crns.models.inhibitory import InhibitoryChemicalReactionNetwork

@pytest.fixture
def default_inhibitory_crn():
    return InhibitoryChemicalReactionNetwork()

@pytest.fixture
def parameterized_inhibitory_crn():
    return InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]]], {((1,1,0,0),(0,0,1,0)):['d']})

@pytest.fixture
def parameterized_many_inhibitory_crn():
    return InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]],[[0,0,2,0],[0,0,0,3]]], {((1,1,0,0),(0,0,1,0)):['d']})

@pytest.fixture
def parameterized_other_inhibitory_crn():
    return InhibitoryChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,0]],[[0,0,2,0],[0,0,0,3]]], {((1,1,0,0),(0,0,1,0)):['d']})

class TestInitialization():
    def test_default_initialization(self, default_inhibitory_crn):
        assert default_inhibitory_crn.getSpecies() == []
        assert default_inhibitory_crn.getReactions() == []
        assert default_inhibitory_crn.getInhibitors() == {}

    def test_parameterized_initialization(self, parameterized_inhibitory_crn):
        assert parameterized_inhibitory_crn.getSpecies() == ['a','b','c','d']
        assert parameterized_inhibitory_crn.getReactions() == [[[1,1,0,0],[0,0,1,0]]]
        assert parameterized_inhibitory_crn.getInhibitors() == {((1,1,0,0),(0,0,1,0)):['d']}

class TestSpeciesAddition():
    def test_species_addition_changes_inhibitor(self, parameterized_inhibitory_crn):
        wasAdded = parameterized_inhibitory_crn.addSpecies('e')

        assert wasAdded == True
        assert parameterized_inhibitory_crn.getSpecies() == ['a','b','c','d','e']
        assert parameterized_inhibitory_crn.getReactions() == [[[1,1,0,0,0],[0,0,1,0,0]]]
        assert parameterized_inhibitory_crn.getInhibitors() == {((1,1,0,0,0),(0,0,1,0,0)):['d']}

class TestInhibitorAddition():
    def test_inhibitor_addition(self, parameterized_many_inhibitory_crn):
        wasAdded = parameterized_many_inhibitory_crn.addInhibitor([[0,0,2,0],[0,0,0,3]],['a'])

        assert wasAdded == True
        assert parameterized_many_inhibitory_crn.getInhibitors() == {((1,1,0,0),(0,0,1,0)):['d'],((0,0,2,0),(0,0,0,3)):['a']}

    def test_inhibitor_addition_expansion(self, parameterized_many_inhibitory_crn):
        wasAdded = parameterized_many_inhibitory_crn.addInhibitor([[1,1,0,0],[0,0,1,0]],['c'])

        assert wasAdded == True
        assert parameterized_many_inhibitory_crn.getInhibitors() == {((1,1,0,0),(0,0,1,0)):['c','d']}

class TestSpeciesDeletion():
    def test_species_deletion_changes_inhibitor(self, parameterized_inhibitory_crn):
        wasDeleted = parameterized_inhibitory_crn.deleteSpecies('b')

        assert wasDeleted == True
        assert parameterized_inhibitory_crn.getSpecies() == ['a','c','d']
        assert parameterized_inhibitory_crn.getReactions() == [[[1,0,0],[0,1,0]]]
        assert parameterized_inhibitory_crn.getInhibitors() == {((1,0,0),(0,1,0)):['d']}

    def test_species_deletion_removes_inhibitor(self, parameterized_inhibitory_crn):
        wasDeleted = parameterized_inhibitory_crn.deleteSpecies('d')

        assert wasDeleted == True
        assert parameterized_inhibitory_crn.getSpecies() == ['a','b','c']
        assert parameterized_inhibitory_crn.getReactions() == [[[1,1,0],[0,0,1]]]
        assert parameterized_inhibitory_crn.getInhibitors() == {}

class TestReactionDeletion():
    def test_reaction_deletion_removes_inhibitor(self, parameterized_inhibitory_crn):
        wasDeleted = parameterized_inhibitory_crn.deleteReaction([[1,1,0,0],[0,0,1,0]])

        assert wasDeleted == True
        assert parameterized_inhibitory_crn.getSpecies() == ['a','b','c','d']
        assert parameterized_inhibitory_crn.getReactions() == []
        assert parameterized_inhibitory_crn.getInhibitors() == {}

class TestIsReactionApplicable():
    def test_applicable_reactions(self, parameterized_inhibitory_crn):
        isApplicable1 = parameterized_inhibitory_crn.isReactionApplicable([[1,1,0,0],[0,0,1,0]],[1,1,0,0])
        isApplicable2 = parameterized_inhibitory_crn.isReactionApplicable([[1,1,0,0],[0,0,1,0]],[5,6,1,0])

        assert isApplicable1 == True
        assert isApplicable2 == True

    def test_nonapplicable_reactions(self, parameterized_inhibitory_crn):
        isApplicable1 = parameterized_inhibitory_crn.isReactionApplicable([[1,1,0,0],[0,0,1,0]],[0,0,0,0])
        isApplicable2 = parameterized_inhibitory_crn.isReactionApplicable([[1,1,0,0],[0,0,1,0]],[100,0,5,0])
    
        assert isApplicable1 == False
        assert isApplicable2 == False

    def test_inhibited_reactions(self, parameterized_inhibitory_crn):
        isApplicable1 = parameterized_inhibitory_crn.isReactionApplicable([[1,1,0,0],[0,0,1,0]],[1,1,0,3])
        isApplicable2 = parameterized_inhibitory_crn.isReactionApplicable([[1,1,0,0],[0,0,1,0]],[50,10,5,1])
    
        assert isApplicable1 == False
        assert isApplicable2 == False

    def test_invalid_cases(self, parameterized_inhibitory_crn, capsys):
        isApplicable1 = parameterized_inhibitory_crn.isReactionApplicable([[1,1,0,0],[0,0,1,0]],'config')
        isApplicable2 = parameterized_inhibitory_crn.isReactionApplicable([[1,'1',0,0],[0,0,1,0]],[1,1,0,0])
        captured = capsys.readouterr()

        assert captured.out == "An error arose when checking applicability!\nAn error arose when checking applicability!\n"
        assert isApplicable1 == False
        assert isApplicable2 == False

if __name__ == "__main__":
    pytest.main()
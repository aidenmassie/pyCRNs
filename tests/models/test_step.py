import pytest

from crns.models.step import StepChemicalReactionNetwork

@pytest.fixture
def default_step_crn():
    return StepChemicalReactionNetwork()

@pytest.fixture
def parameterized_step_crn():
    return StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [[3,2,4]])

@pytest.fixture
def parameterized_many_step_crn():
    return StepChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]], [[3,2,4],[1,1,1],[3,2,4]])

@pytest.fixture
def parameterized_step_crn_unsorted():
    return StepChemicalReactionNetwork(['a','b','d'], [[[1,1,0],[0,0,1]]], [[3,2,4]])

class TestInitialization():
    def test_default_initialization(self, default_step_crn):
        assert isinstance(default_step_crn, StepChemicalReactionNetwork)
        assert default_step_crn.getSpecies() == []
        assert default_step_crn.getReactions() == []
        assert default_step_crn.getSteps() == []

    def test_parameterized_initialization(self, parameterized_step_crn):
        assert parameterized_step_crn.getSpecies() == ['a','b','c']
        assert parameterized_step_crn.getReactions() == [[[1,1,0],[0,0,1]]]
        assert parameterized_step_crn.getSteps() == [[3,2,4]]

class TestSpeciesAddition():
    def test_species_addition_changes_step(self, parameterized_step_crn):
        wasAdded = parameterized_step_crn.addSpecies('d')

        assert wasAdded == True
        assert parameterized_step_crn.getSpecies() == ['a','b','c','d']
        assert parameterized_step_crn.getReactions() == [[[1,1,0,0],[0,0,1,0]]]
        assert parameterized_step_crn.getSteps() == [[3,2,4,0]]
    
    def test_species_addition_changes_step_sorting(self, parameterized_step_crn_unsorted):
        wasAdded = parameterized_step_crn_unsorted.addSpecies('c')

        assert wasAdded == True
        assert parameterized_step_crn_unsorted.getSpecies() == ['a','b','c','d']
        assert parameterized_step_crn_unsorted.getReactions() == [[[1,1,0,0],[0,0,0,1]]]
        assert parameterized_step_crn_unsorted.getSteps() == [[3,2,0,4]]

    def test_block_duplicate_species_addition(self, parameterized_step_crn, capsys):
        wasAdded = parameterized_step_crn.addSpecies('c')
        captured = capsys.readouterr()

        assert wasAdded == False
        assert captured.out == "c is already in species set!\n"
        assert parameterized_step_crn.getSpecies() == ['a','b','c']
        assert parameterized_step_crn.getReactions() == [[[1,1,0],[0,0,1]]]
        assert parameterized_step_crn.getSteps() == [[3,2,4]]

class TestStepAddition():
    def test_step_addition(self, parameterized_step_crn):
        wasAdded = parameterized_step_crn.addStep([5,10,3])

        assert wasAdded == True
        assert parameterized_step_crn.getSteps() == [[3,2,4],[5,10,3]]

class TestSpeciesDeletion():
    def test_species_deletion_changes_step(self, parameterized_step_crn):
        wasDeleted = parameterized_step_crn.deleteSpecies('b')

        assert wasDeleted == True
        assert parameterized_step_crn.getSpecies() == ['a','c']
        assert parameterized_step_crn.getReactions() == [[[1,0],[0,1]]]
        assert parameterized_step_crn.getSteps() == [[3,4]]
    
    def test_block_missing_species_deletion(self, parameterized_step_crn, capsys):
        wasDeleted = parameterized_step_crn.deleteSpecies('d')
        captured = capsys.readouterr()

        assert wasDeleted == False
        assert captured.out == "d is not in species set!\n"
        assert parameterized_step_crn.getSpecies() == ['a','b','c']
        assert parameterized_step_crn.getReactions() == [[[1,1,0],[0,0,1]]]
        assert parameterized_step_crn.getSteps() == [[3,2,4]]

class TestStepDeletion():
    def test_step_deletion(self, parameterized_step_crn):
        wasDeleted = parameterized_step_crn.deleteStep([3,2,4])

        assert wasDeleted == True
        assert parameterized_step_crn.getSteps() == []

    def test_indexed_step_deletion(self, parameterized_many_step_crn):
        wasDeleted = parameterized_many_step_crn.deleteStep([3,2,4],2)

        assert wasDeleted == True
        assert parameterized_many_step_crn.getSteps() == [[3,2,4],[1,1,1]]

    def test_block_missing_step_deletion(self, parameterized_step_crn, capsys):
        wasDeleted = parameterized_step_crn.deleteStep([3,2,0])
        captured = capsys.readouterr()

        assert wasDeleted == False
        assert captured.out == "[3, 2, 0] is not in step set!\n"
        assert parameterized_step_crn.getSteps() == [[3,2,4]]

    def test_block_missing_indexed_step_deletion(self, parameterized_many_step_crn, capsys):
        wasDeleted = parameterized_many_step_crn.deleteStep([3,2,4],1)
        captured = capsys.readouterr()

        assert wasDeleted == False
        assert captured.out == "[3, 2, 4] is not found at index 1 in step set!\n"
        assert parameterized_many_step_crn.getSteps() == [[3,2,4],[1,1,1],[3,2,4]]


    def test_block_out_of_range_indexed_step_deletion(self, parameterized_many_step_crn, capsys):
        wasDeleted = parameterized_many_step_crn.deleteStep([3,2,4],3)
        captured = capsys.readouterr()

        assert wasDeleted == False
        assert captured.out == "Index 3 is out of range of step set!\n"
        assert parameterized_many_step_crn.getSteps() == [[3,2,4],[1,1,1],[3,2,4]]

class TestReactionApplication():
    def test_apply_appliciable_reaction(self, parameterized_step_crn):
        new_config = parameterized_step_crn.applyReaction([[1,1,0],[0,0,1]],[[4,1,3],0])
        assert new_config == [3,0,4]

    def test_unappliciable_reaction(self, parameterized_step_crn):
        new_config = parameterized_step_crn.applyReaction([[1,1,0],[0,0,1]],[[0,1,0],0])
        assert new_config == [0,1,0]

    def test_invalid_cases(self, parameterized_step_crn, capsys):
        new_config1 = parameterized_step_crn.applyReaction([[1,1,0],[0,0,1]],['config','steps'])
        new_config2 = parameterized_step_crn.applyReaction([[1,'1',0],[0,0,1]],[[1,1,0],0])
        captured = capsys.readouterr()

        assert captured.out == "An error arose when checking applicability!\nAn error arose when checking applicability!\n"
        assert new_config1 == 'config'
        assert new_config2 == [1,1,0]

class TestStepChange():
    def test_apply_step_change(self, parameterized_step_crn):
        new_config = parameterized_step_crn.changeStep([[3,0,4],0])
        assert new_config == [[6,2,8],1]

    def test_block_step_change(self, parameterized_step_crn):
        new_config = parameterized_step_crn.changeStep([[4,1,3],0])
        assert new_config == [[4,1,3],0]

    def test_invalid_cases(self, parameterized_many_step_crn, capsys):
        new_config1 = parameterized_many_step_crn.changeStep([[3,0,4], -1])
        new_config2 = parameterized_many_step_crn.changeStep([[3,0,4], 4])
        captured = capsys.readouterr()

        assert captured.out == "Step index -1 is out of range of step set!\nStep index 4 is out of range of step set!\n"
        assert new_config1 == [[3,0,4],-1]
        assert new_config2 == [[3,0,4],4]

if __name__ == "__main__":
    pytest.main()
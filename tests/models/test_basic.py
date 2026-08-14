import pytest

from crns.models.basic import ChemicalReactionNetwork

@pytest.fixture
def default_basic_crn():
    return ChemicalReactionNetwork()

@pytest.fixture
def parameterized_basic_crn():
    return ChemicalReactionNetwork(['a','b','c'], [[[1,1,0],[0,0,1]]])

@pytest.fixture
def parameterized_basic_crn_unsorted():
    return ChemicalReactionNetwork(['a','b','d'], [[[1,1,0],[0,0,1]]])

class TestInitialization():
    def test_default_initialization(self, default_basic_crn):
        assert isinstance(default_basic_crn, ChemicalReactionNetwork)
        assert default_basic_crn.getSpecies() == []
        assert default_basic_crn.getReactions() == []

    def test_parameterized_initialization(self, parameterized_basic_crn):
        assert parameterized_basic_crn.getSpecies() == ['a','b','c']
        assert parameterized_basic_crn.getReactions() == [[[1,1,0],[0,0,1]]]

class TestSpeciesAddition():
    def test_species_addition(self, parameterized_basic_crn):
        wasAdded = parameterized_basic_crn.addSpecies('d')

        assert wasAdded == True
        assert parameterized_basic_crn.getSpecies() == ['a','b','c','d']
        assert parameterized_basic_crn.getReactions() == [[[1,1,0,0],[0,0,1,0]]]

    def test_species_addition_sorting(self, parameterized_basic_crn_unsorted):
        parameterized_basic_crn_unsorted.addSpecies('c')

        assert parameterized_basic_crn_unsorted.getSpecies() == ['a','b','c','d']
        assert parameterized_basic_crn_unsorted.getReactions() == [[[1,1,0,0],[0,0,0,1]]]

    def test_block_duplicate_species_addition(self, parameterized_basic_crn, capsys):
        wasAdded = parameterized_basic_crn.addSpecies('c')
        captured = capsys.readouterr()

        assert wasAdded == False
        assert captured.out == "c is already in species set!\n"
        assert parameterized_basic_crn.getSpecies() == ['a','b','c']
        assert parameterized_basic_crn.getReactions() == [[[1,1,0],[0,0,1]]]

class TestReactionAddition():
    def test_reaction_addition(self, parameterized_basic_crn):
        wasAdded = parameterized_basic_crn.addReaction([[2,0,1],[4,3,1]])

        assert wasAdded == True
        assert parameterized_basic_crn.getReactions() == [[[1,1,0],[0,0,1]],[[2,0,1],[4,3,1]]]

    def test_reaction_addition_sorting(self, parameterized_basic_crn_unsorted):
        parameterized_basic_crn_unsorted.addReaction([[0,1,1],[2,1,0]])

        assert parameterized_basic_crn_unsorted.getReactions() == [[[0,1,1],[2,1,0]],[[1,1,0],[0,0,1]]]

    def test_block_duplicate_reaction_addition(self, parameterized_basic_crn, capsys):
        wasAdded = parameterized_basic_crn.addReaction([[1,1,0],[0,0,1]])
        captured = capsys.readouterr()

        assert wasAdded == False
        assert captured.out == "[[1, 1, 0], [0, 0, 1]] is already in reaction set!\n"
        assert parameterized_basic_crn.getSpecies() == ['a','b','c']
        assert parameterized_basic_crn.getReactions() == [[[1,1,0],[0,0,1]]]

class TestSpeciesDeletion():
    def test_species_deletion(self, parameterized_basic_crn):
        wasDeleted = parameterized_basic_crn.deleteSpecies('b')

        assert wasDeleted == True
        assert parameterized_basic_crn.getSpecies() == ['a','c']
        assert parameterized_basic_crn.getReactions() == [[[1,0],[0,1]]]

    def test_block_missing_species_deletion(self, parameterized_basic_crn, capsys):
        wasDeleted = parameterized_basic_crn.deleteSpecies('d')
        captured = capsys.readouterr()

        assert wasDeleted == False
        assert captured.out == "d is not in species set!\n"
        assert parameterized_basic_crn.getSpecies() == ['a','b','c']
        assert parameterized_basic_crn.getReactions() == [[[1,1,0],[0,0,1]]]

class TestReactionDeletion():
    def test_reaction_deletion(self, parameterized_basic_crn):
        wasDeleted = parameterized_basic_crn.deleteReaction([[1,1,0],[0,0,1]])

        assert wasDeleted == True
        assert parameterized_basic_crn.getReactions() == []

    def test_block_missing_reaction_deletion(self, parameterized_basic_crn, capsys):
        wasDeleted = parameterized_basic_crn.deleteReaction([[1,1,2],[0,0,1]])
        captured = capsys.readouterr()

        assert wasDeleted == False
        assert captured.out == "[[1, 1, 2], [0, 0, 1]] is not in reaction set!\n"
        assert parameterized_basic_crn.getReactions() == [[[1,1,0],[0,0,1]]]

class TestIsReactionApplicable():
    def test_applicable_reactions(self, parameterized_basic_crn):
        isApplicable1 = parameterized_basic_crn.isReactionApplicable([[1,1,0],[0,0,1]],[1,1,0])
        isApplicable2 = parameterized_basic_crn.isReactionApplicable([[1,1,0],[0,0,1]],[5,6,1])

        assert isApplicable1 == True
        assert isApplicable2 == True

    def test_nonapplicable_reactions(self, parameterized_basic_crn):
        isApplicable1 = parameterized_basic_crn.isReactionApplicable([[1,1,0],[0,0,1]],[0,0,0])
        isApplicable2 = parameterized_basic_crn.isReactionApplicable([[1,1,0],[0,0,1]],[100,0,5])
    
        assert isApplicable1 == False
        assert isApplicable2 == False

    def test_invalid_cases(self, parameterized_basic_crn, capsys):
        isApplicable1 = parameterized_basic_crn.isReactionApplicable([[1,1,0],[0,0,1]],'config')
        isApplicable2 = parameterized_basic_crn.isReactionApplicable([[1,'1',0],[0,0,1]],[1,1,0])
        captured = capsys.readouterr()

        assert captured.out == "An error arose when checking applicability!\nAn error arose when checking applicability!\n"
        assert isApplicable1 == False
        assert isApplicable2 == False

class TestReactionApplication():
    def test_apply_appliciable_reaction(self, parameterized_basic_crn):
        new_config = parameterized_basic_crn.applyReaction([[1,1,0],[0,0,1]],[4,1,3])
        assert new_config == [3,0,4]

    def test_unappliciable_reaction(self, parameterized_basic_crn):
        new_config = parameterized_basic_crn.applyReaction([[1,1,0],[0,0,1]],[0,1,0])
        assert new_config == [0,1,0]

    def test_invalid_cases(self, parameterized_basic_crn, capsys):
        new_config1 = parameterized_basic_crn.applyReaction([[1,1,0],[0,0,1]],'config')
        new_config2 = parameterized_basic_crn.applyReaction([[1,'1',0],[0,0,1]],[1,1,0])
        new_config3 = parameterized_basic_crn.applyReaction(12,100)
        captured = capsys.readouterr()

        assert captured.out == "An error arose when checking applicability!\nAn error arose when checking applicability!\nAn error arose when checking applicability!\n"
        assert new_config1 == 'config'
        assert new_config2 == [1,1,0]
        assert new_config3 == 100

class TestReactionNotation():
    def test_normal_reaction_notation(self, parameterized_basic_crn):
        reaction1 = parameterized_basic_crn.reactionNotation([[1,1,0],[0,0,1]])
        reaction2 = parameterized_basic_crn.reactionNotation([[0,1,1],[2,1,0]])

        assert reaction1 == 'a + b -> c'
        assert reaction2 == 'b + c -> 2a + b'

    def test_autogenesis_reaction_notation(self, parameterized_basic_crn):
        autogenesis_reaction = parameterized_basic_crn.reactionNotation([[0,0,0],[2,1,0]])

        assert autogenesis_reaction == '0 -> 2a + b'

    def test_void_reaction_notation(self, parameterized_basic_crn):
        void_reaction = parameterized_basic_crn.reactionNotation([[1,1,0],[0,0,0]])

        assert void_reaction == 'a + b -> 0'

    def test_invalid_cases(self, parameterized_basic_crn, capsys):
        reaction1 = parameterized_basic_crn.reactionNotation('reaction')
        reaction2 = parameterized_basic_crn.reactionNotation([[1,1,0],[0,0,0,1]])
        captured = capsys.readouterr()

        assert captured.out == "An error arose when writing reaction notation!\nAn error arose when writing reaction notation!\n"
        assert reaction1 == ''
        assert reaction2 == ''

if __name__ == "__main__":
    pytest.main()
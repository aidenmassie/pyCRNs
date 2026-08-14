import pytest

from crns.models.parallel import SingleInstructionParallelChemicalReactionNetwork

@pytest.fixture
def parameterized_si_parallel_crn():
    return SingleInstructionParallelChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,1]]])

class TestDefaultInitialization():
    def test_default_parallel_creation(self, parameterized_si_parallel_crn):
        assert isinstance(parameterized_si_parallel_crn, SingleInstructionParallelChemicalReactionNetwork)

class TestReactionApplication():
    def test_applicable_si_reactions(self, parameterized_si_parallel_crn):
        isApplicable1 = parameterized_si_parallel_crn.isReactionApplicable([[[1,1,0,0],[0,0,1,1]],[[1,1,0,0],[0,0,1,1]],[[1,1,0,0],[0,0,1,1]],[[1,1,0,0],[0,0,1,1]]],[5,4,0,1])
        isApplicable2 = parameterized_si_parallel_crn.isReactionApplicable([[[0,0,1,1],[1,1,0,0]],[[0,0,1,1],[1,1,0,0]]],[1,4,4,2])

        assert isApplicable1 == True
        assert isApplicable2 == True

    def test_unapplicable_si_reactions(self, parameterized_si_parallel_crn):
        isApplicable = parameterized_si_parallel_crn.isReactionApplicable([[[1,1,0,0],[0,0,1,1]],[[1,1,0,0],[0,0,1,1]]],[5,4,0,1])

        assert isApplicable == False
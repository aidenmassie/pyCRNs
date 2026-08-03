import pytest, re

from crns.models.parallel import *

class TestDefaultInitialization():
    def test_default_si_parallel_creation(self):
        a = SingleInstructionParallelChemicalReactionNetwork()
        assert isinstance(a, SingleInstructionParallelChemicalReactionNetwork)

    def test_default_mi_parallel_creation(self):
        a = MultipleInstructionParallelChemicalReactionNetwork()
        assert isinstance(a, MultipleInstructionParallelChemicalReactionNetwork)

    def test_default_ui_parallel_creation(self):
        a = UniqueInstructionParallelChemicalReactionNetwork()
        assert isinstance(a, UniqueInstructionParallelChemicalReactionNetwork)

class TestIsReactionApplicable():
    def test_applicable_si_reactions(self):
        a = SingleInstructionParallelChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,1]],[[0,0,1,1],[1,1,0,0]]])
        assert a.isReactionApplicable([[[1,1,0,0],[0,0,1,1]],[[1,1,0,0],[0,0,1,1]],[[1,1,0,0],[0,0,1,1]],[[1,1,0,0],[0,0,1,1]]],[5,4,0,1]) == True
        assert a.isReactionApplicable([[[0,0,1,1],[1,1,0,0]],[[0,0,1,1],[1,1,0,0]]],[1,4,4,2]) == True

    def test_nonapplicable_si_reactions(self):
        a = SingleInstructionParallelChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,1]],[[0,0,1,1],[1,1,0,0]]])
        assert a.isReactionApplicable([[[1,1,0,0],[0,0,1,1]],[[1,1,0,0],[0,0,1,1]]],[5,4,0,1]) == False

    def test_si_reactions_applicability(self):
        a = SingleInstructionParallelChemicalReactionNetwork(['a','b','c','d'], [[[1,1,0,0],[0,0,1,1]],[[0,0,1,1],[1,1,0,0]]])
        with pytest.raises(ValueError, match = 'Reactions param is empty'):
            a.isReactionApplicable([],[1,1,0,0])
        with pytest.raises(ValueError, match = 'Reactions param does not consist of the same reactions'):
            a.isReactionApplicable([[[1,1,0,0],[0,0,1,1]],[[0,0,1,1],[1,1,0,0]]],[1,1,0,0])
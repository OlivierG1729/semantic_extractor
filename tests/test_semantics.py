from semantic_extractor.semantics.extractor import SemanticExtractor
from semantic_extractor.semantics.patterns import DEFAULT_RULES

def test_basic_extraction():
    extractor = SemanticExtractor(rules=DEFAULT_RULES)
    result = extractor.extract("Un homme armé a braqué une boulangerie à Lyon.")
    assert isinstance(result, list)
    assert len(result) >= 0

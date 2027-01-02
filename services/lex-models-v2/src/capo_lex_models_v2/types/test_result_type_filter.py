"""Generated from Smithy shape ``com.amazonaws.lexmodelsv2#TestResultTypeFilter``."""

from typing import Literal, TypeAlias

TestResultTypeFilter: TypeAlias = Literal[
    "OverallTestResults",
    "ConversationLevelTestResults",
    "IntentClassificationTestResults",
    "SlotResolutionTestResults",
    "UtteranceLevelResults",
]


# --- restJson1 ser/de ---
def _serialize_json(value: TestResultTypeFilter) -> str:
    return value

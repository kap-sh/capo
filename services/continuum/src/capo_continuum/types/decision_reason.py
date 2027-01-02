"""Generated from Smithy shape ``com.amazonaws.continuum#DecisionReason``."""

from typing import Literal, TypeAlias, cast

"""<p>Why a decision was made.</p>"""
DecisionReason: TypeAlias = Literal[
    "NO_DENY_MATCH",
    "MALICIOUS_PACKAGE",
    "POLICY_RULE_MATCHED",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: str) -> DecisionReason:
    return cast(DecisionReason, data)

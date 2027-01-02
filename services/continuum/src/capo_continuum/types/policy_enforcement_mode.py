"""Generated from Smithy shape ``com.amazonaws.continuum#PolicyEnforcementMode``."""

from typing import Literal, TypeAlias, cast

"""<p>The enforcement mode of a rule in a customer-managed policy.</p>"""
PolicyEnforcementMode: TypeAlias = Literal[
    "AUDIT",
    "ENFORCE",
]


# --- restJson1 ser/de ---
def _serialize_json(value: PolicyEnforcementMode) -> str:
    return value


def _deserialize_json(data: str) -> PolicyEnforcementMode:
    return cast(PolicyEnforcementMode, data)

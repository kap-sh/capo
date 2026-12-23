"""Generated from Smithy shape ``com.amazonaws.continuum#FindingStatus``."""

from typing import Literal, TypeAlias, cast

"""The lifecycle status of a finding as it moves through Continuum's processing pipeline. CONFIRMED, DISCARDED, and NOT_PURSUED are terminal states. A CONFIRMED finding is associated with an issue, which owns the subsequent remediation lifecycle. The finding's own status doesn't change after that. Clients must tolerate status values added in the future."""
FindingStatus: TypeAlias = Literal[
    "SUBMITTED",
    "VALIDATING",
    "CONFIRMED",
    "DISCARDED",
    "NOT_PURSUED",
]


# --- restJson1 ser/de ---
def serialize_json(value: FindingStatus) -> str:
    return value


def deserialize_json(data: str) -> FindingStatus:
    return cast(FindingStatus, data)

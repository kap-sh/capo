"""Generated from Smithy shape ``com.amazonaws.controltower#RemediationTypes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_controltower.types.remediation_type

RemediationTypes: TypeAlias = list[
    "capo_controltower.types.remediation_type.RemediationType"
]


# --- restJson1 ser/de ---
def _serialize_json(value: RemediationTypes) -> list:
    import capo_controltower.types.remediation_type

    out: list = []
    for item in value:
        out.append(capo_controltower.types.remediation_type._serialize_json(item))
    return out


def _deserialize_json(data: list) -> RemediationTypes:
    import capo_controltower.types.remediation_type

    out: RemediationTypes = []
    for item in data:
        if item is None:
            continue
        out.append(capo_controltower.types.remediation_type._deserialize_json(item))
    return out

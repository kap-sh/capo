"""Generated from Smithy shape ``com.amazonaws.securityhub#AssociatedStandardsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.associated_standard

AssociatedStandardsList: TypeAlias = list[
    "capo_securityhub.types.associated_standard.AssociatedStandard"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AssociatedStandardsList) -> list:
    import capo_securityhub.types.associated_standard

    out: list = []
    for item in value:
        out.append(capo_securityhub.types.associated_standard._serialize_json(item))
    return out


def _deserialize_json(data: list) -> AssociatedStandardsList:
    import capo_securityhub.types.associated_standard

    out: AssociatedStandardsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securityhub.types.associated_standard._deserialize_json(item))
    return out

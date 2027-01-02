"""Generated from Smithy shape ``com.amazonaws.wellarchitected#AdditionalResourcesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wellarchitected.types.additional_resources

AdditionalResourcesList: TypeAlias = list[
    "capo_wellarchitected.types.additional_resources.AdditionalResources"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AdditionalResourcesList:
    import capo_wellarchitected.types.additional_resources

    out: AdditionalResourcesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wellarchitected.types.additional_resources._deserialize_json(item)
        )
    return out

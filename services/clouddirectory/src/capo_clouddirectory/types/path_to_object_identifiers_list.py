"""Generated from Smithy shape ``com.amazonaws.clouddirectory#PathToObjectIdentifiersList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_clouddirectory.types.path_to_object_identifiers

PathToObjectIdentifiersList: TypeAlias = list[
    "capo_clouddirectory.types.path_to_object_identifiers.PathToObjectIdentifiers"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PathToObjectIdentifiersList:
    import capo_clouddirectory.types.path_to_object_identifiers

    out: PathToObjectIdentifiersList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_clouddirectory.types.path_to_object_identifiers._deserialize_json(item)
        )
    return out

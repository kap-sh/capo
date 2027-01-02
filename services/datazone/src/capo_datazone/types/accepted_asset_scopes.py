"""Generated from Smithy shape ``com.amazonaws.datazone#AcceptedAssetScopes``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.accepted_asset_scope

AcceptedAssetScopes: TypeAlias = list[
    "capo_datazone.types.accepted_asset_scope.AcceptedAssetScope"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AcceptedAssetScopes) -> list:
    import capo_datazone.types.accepted_asset_scope

    out: list = []
    for item in value:
        out.append(capo_datazone.types.accepted_asset_scope._serialize_json(item))
    return out

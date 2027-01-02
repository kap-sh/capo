"""Generated from Smithy shape ``com.amazonaws.datazone#AssetRevisions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_datazone.types.asset_revision

AssetRevisions: TypeAlias = list["capo_datazone.types.asset_revision.AssetRevision"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> AssetRevisions:
    import capo_datazone.types.asset_revision

    out: AssetRevisions = []
    for item in data:
        if item is None:
            continue
        out.append(capo_datazone.types.asset_revision._deserialize_json(item))
    return out

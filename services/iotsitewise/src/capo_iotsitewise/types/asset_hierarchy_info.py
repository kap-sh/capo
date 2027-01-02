"""Generated from Smithy shape ``com.amazonaws.iotsitewise#AssetHierarchyInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.id


class AssetHierarchyInfo(TypedDict, closed=True):
    parent_asset_id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the parent asset in this asset relationship.</p>"""
    child_asset_id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the child asset in this asset relationship.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssetHierarchyInfo:
    out: AssetHierarchyInfo = {}  # type: ignore[typeddict-item]
    if data.get("parentAssetId") is not None:
        out["parent_asset_id"] = data["parentAssetId"]
    if data.get("childAssetId") is not None:
        out["child_asset_id"] = data["childAssetId"]
    return out

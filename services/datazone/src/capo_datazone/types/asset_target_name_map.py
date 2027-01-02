"""Generated from Smithy shape ``com.amazonaws.datazone#AssetTargetNameMap``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.asset_id


class AssetTargetNameMap(TypedDict, closed=True):
    asset_id: "capo_datazone.types.asset_id.AssetId"
    """<p>The identifier of the inventory asset.</p>"""
    target_name: "str"
    """<p>The target name in the asset target name map.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AssetTargetNameMap) -> dict:
    out: dict = {}
    out["assetId"] = value["asset_id"]
    out["targetName"] = value["target_name"]
    return out

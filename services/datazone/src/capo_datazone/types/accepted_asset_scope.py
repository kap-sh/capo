"""Generated from Smithy shape ``com.amazonaws.datazone#AcceptedAssetScope``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datazone.types.asset_id
    import capo_datazone.types.filter_ids


class AcceptedAssetScope(TypedDict, closed=True):
    asset_id: "capo_datazone.types.asset_id.AssetId"
    """<p>The asset ID of the accepted asset scope.</p>"""
    filter_ids: "capo_datazone.types.filter_ids.FilterIds"
    """<p>The filter IDs of the accepted asset scope.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AcceptedAssetScope) -> dict:
    out: dict = {}
    out["assetId"] = value["asset_id"]
    import capo_datazone.types.filter_ids

    out["filterIds"] = capo_datazone.types.filter_ids._serialize_json(
        value["filter_ids"]
    )
    return out

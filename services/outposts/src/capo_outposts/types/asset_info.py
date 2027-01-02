"""Generated from Smithy shape ``com.amazonaws.outposts#AssetInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_outposts.types.asset_id
    import capo_outposts.types.asset_location
    import capo_outposts.types.asset_type
    import capo_outposts.types.compute_attributes
    import capo_outposts.types.rack_id


class AssetInfo(TypedDict, closed=True):
    asset_id: NotRequired["capo_outposts.types.asset_id.AssetId"]
    """<p> The ID of the asset. An Outpost asset can be a single server within an Outposts rack or an Outposts server configuration.</p>"""
    rack_id: NotRequired["capo_outposts.types.rack_id.RackId"]
    """<p> The rack ID of the asset. </p>"""
    asset_type: NotRequired["capo_outposts.types.asset_type.AssetType"]
    """<p> The type of the asset. </p>"""
    compute_attributes: NotRequired[
        "capo_outposts.types.compute_attributes.ComputeAttributes"
    ]
    """<p> Information about compute hardware assets. </p>"""
    asset_location: NotRequired["capo_outposts.types.asset_location.AssetLocation"]
    """<p> The position of an asset in a rack. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> AssetInfo:
    out: AssetInfo = {}  # type: ignore[typeddict-item]
    if data.get("AssetId") is not None:
        out["asset_id"] = data["AssetId"]
    if data.get("RackId") is not None:
        out["rack_id"] = data["RackId"]
    if data.get("AssetType") is not None:
        import capo_outposts.types.asset_type

        out["asset_type"] = capo_outposts.types.asset_type._deserialize_json(
            data["AssetType"]
        )
    if data.get("ComputeAttributes") is not None:
        import capo_outposts.types.compute_attributes

        out["compute_attributes"] = (
            capo_outposts.types.compute_attributes._deserialize_json(
                data["ComputeAttributes"]
            )
        )
    if data.get("AssetLocation") is not None:
        import capo_outposts.types.asset_location

        out["asset_location"] = capo_outposts.types.asset_location._deserialize_json(
            data["AssetLocation"]
        )
    return out

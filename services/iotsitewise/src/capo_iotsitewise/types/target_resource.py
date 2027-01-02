"""Generated from Smithy shape ``com.amazonaws.iotsitewise#TargetResource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iotsitewise.types.id


class TargetResource(TypedDict, closed=True):
    asset_id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the asset, in UUID format.</p>"""
    computation_model_id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the computation model.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TargetResource) -> dict:
    out: dict = {}
    if "asset_id" in value:
        out["assetId"] = value["asset_id"]
    if "computation_model_id" in value:
        out["computationModelId"] = value["computation_model_id"]
    return out


def _deserialize_json(data: dict) -> TargetResource:
    out: TargetResource = {}  # type: ignore[typeddict-item]
    if data.get("assetId") is not None:
        out["asset_id"] = data["assetId"]
    if data.get("computationModelId") is not None:
        out["computation_model_id"] = data["computationModelId"]
    return out

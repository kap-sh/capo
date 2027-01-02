"""Generated from Smithy shape ``com.amazonaws.iotsitewise#UpdateAssetModelResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iotsitewise.errors import DeserializationError

if TYPE_CHECKING:
    import capo_iotsitewise.types.asset_model_status
    import capo_iotsitewise.types.id


class UpdateAssetModelResponse(TypedDict, closed=True):
    asset_model_id: NotRequired["capo_iotsitewise.types.id.ID"]
    """<p>The ID of the asset model.</p>"""
    asset_model_status: "capo_iotsitewise.types.asset_model_status.AssetModelStatus"
    """<p>The status of the asset model, which contains a state (<code>UPDATING</code> after successfully calling this operation) and any error message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> UpdateAssetModelResponse:
    out: UpdateAssetModelResponse = {}  # type: ignore[typeddict-item]
    if data.get("assetModelId") is not None:
        out["asset_model_id"] = data["assetModelId"]
    if data.get("assetModelStatus") is not None:
        import capo_iotsitewise.types.asset_model_status

        out["asset_model_status"] = (
            capo_iotsitewise.types.asset_model_status._deserialize_json(
                data["assetModelStatus"]
            )
        )
    else:
        raise DeserializationError(
            "UpdateAssetModelResponse.asset_model_status required"
        )
    return out

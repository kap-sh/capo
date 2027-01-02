"""Generated from Smithy shape ``com.amazonaws.devopsagent#GetAssetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_devops_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_devops_agent.types.asset


class GetAssetResponse(TypedDict, closed=True):
    asset: "capo_devops_agent.types.asset.Asset"
    """<p>The asset object</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAssetResponse:
    out: GetAssetResponse = {}  # type: ignore[typeddict-item]
    if data.get("asset") is not None:
        import capo_devops_agent.types.asset

        out["asset"] = capo_devops_agent.types.asset._deserialize_json(data["asset"])
    else:
        raise DeserializationError("GetAssetResponse.asset required")
    return out

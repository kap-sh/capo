"""Generated from Smithy shape ``com.amazonaws.devopsagent#GetAssetFileResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_devops_agent.errors import DeserializationError

if TYPE_CHECKING:
    import capo_devops_agent.types.asset_file


class GetAssetFileResponse(TypedDict, closed=True):
    file: "capo_devops_agent.types.asset_file.AssetFile"
    """<p>The asset file object</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetAssetFileResponse:
    out: GetAssetFileResponse = {}  # type: ignore[typeddict-item]
    if data.get("file") is not None:
        import capo_devops_agent.types.asset_file

        out["file"] = capo_devops_agent.types.asset_file._deserialize_json(data["file"])
    else:
        raise DeserializationError("GetAssetFileResponse.file required")
    return out

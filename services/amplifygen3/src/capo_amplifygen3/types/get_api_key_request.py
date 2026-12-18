"""Generated from Smithy shape ``com.amazonaws.amplifygen3#GetApiKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.api_key_id
    import capo_amplifygen3.types.branch_arn


class GetApiKeyRequest(TypedDict, closed=True):
    branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn"
    """<p>The Amazon Resource Name (ARN) of the branch that the API key belongs to.</p>"""
    api_key_id: "capo_amplifygen3.types.api_key_id.ApiKeyId"
    """<p>The ID of the API key to return.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetApiKeyRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetApiKeyRequest:
    out: GetApiKeyRequest = {}  # type: ignore[typeddict-item]
    if data.get("BranchArn") is not None:
        out["branch_arn"] = data["BranchArn"]
    else:
        out["branch_arn"] = ""
    if data.get("ApiKeyId") is not None:
        out["api_key_id"] = data["ApiKeyId"]
    else:
        out["api_key_id"] = ""
    return out

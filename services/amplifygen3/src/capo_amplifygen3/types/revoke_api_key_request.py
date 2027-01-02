"""Generated from Smithy shape ``com.amazonaws.amplifygen3#RevokeApiKeyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.api_key_id
    import capo_amplifygen3.types.branch_arn


class RevokeApiKeyRequest(TypedDict, closed=True):
    branch_arn: "capo_amplifygen3.types.branch_arn.BranchArn"
    """<p>The Amazon Resource Name (ARN) of the branch that the API key belongs to.</p>"""
    api_key_id: "capo_amplifygen3.types.api_key_id.ApiKeyId"
    """<p>The ID of the API key to revoke.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RevokeApiKeyRequest) -> dict:
    out: dict = {}
    out["BranchArn"] = value["branch_arn"]
    return out

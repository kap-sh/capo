"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentBranchBackend``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.api_key_id
    import capo_amplifygen3.types.branch_url


class DeploymentBranchBackend(TypedDict, closed=True):
    url: NotRequired["capo_amplifygen3.types.branch_url.BranchUrl"]
    """<p>The URL of the branch's backend when the deployment ran.</p>"""
    publishable_key_id: NotRequired["capo_amplifygen3.types.api_key_id.ApiKeyId"]
    """<p>The ID of the publishable key that the deployment was built with. Use this ID with GetApiKey or RevokeApiKey.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DeploymentBranchBackend) -> dict:
    out: dict = {}
    if "url" in value:
        out["Url"] = value["url"]
    if "publishable_key_id" in value:
        out["PublishableKeyId"] = value["publishable_key_id"]
    return out


def deserialize_json(data: dict) -> DeploymentBranchBackend:
    out: DeploymentBranchBackend = {}  # type: ignore[typeddict-item]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    if data.get("PublishableKeyId") is not None:
        out["publishable_key_id"] = data["PublishableKeyId"]
    return out

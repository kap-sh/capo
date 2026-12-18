"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#GetConfigurationBundleRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.branch_name
    import capo_bedrock_agentcore_control.types.configuration_bundle_id


class GetConfigurationBundleRequest(TypedDict, closed=True):
    bundle_id: "capo_bedrock_agentcore_control.types.configuration_bundle_id.ConfigurationBundleId"
    """<p>The unique identifier of the configuration bundle to retrieve.</p>"""
    branch_name: NotRequired[
        "capo_bedrock_agentcore_control.types.branch_name.BranchName"
    ]
    """<p>The branch name to get the latest version from. If not specified, returns the latest version on the mainline branch.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: GetConfigurationBundleRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> GetConfigurationBundleRequest:
    out: GetConfigurationBundleRequest = {}  # type: ignore[typeddict-item]
    if data.get("bundleId") is not None:
        out["bundle_id"] = data["bundleId"]
    else:
        out["bundle_id"] = ""
    if data.get("branchName") is not None:
        out["branch_name"] = data["branchName"]
    return out

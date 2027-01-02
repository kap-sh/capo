"""Generated from Smithy shape ``com.amazonaws.workspaces#CreateIpGroupResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.ip_group_id


class CreateIpGroupResult(TypedDict, closed=True):
    group_id: NotRequired["capo_workspaces.types.ip_group_id.IpGroupId"]
    """<p>The identifier of the group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateIpGroupResult:
    out: CreateIpGroupResult = {}  # type: ignore[typeddict-item]
    if data.get("GroupId") is not None:
        out["group_id"] = data["GroupId"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> CreateIpGroupResult:
    out: CreateIpGroupResult = {}  # type: ignore[typeddict-item]
    if data.get("GroupId") is not None:
        out["group_id"] = data["GroupId"]
    return out

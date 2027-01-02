"""Generated from Smithy shape ``com.amazonaws.kiroadmin#Group``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.external_id
    import capo_kiro_admin.types.group_display_name


class Group(TypedDict, closed=True):
    group_id: "capo_kiro_admin.types.external_id.ExternalId"
    """The group's ID in your external identity provider."""
    name: NotRequired["capo_kiro_admin.types.group_display_name.GroupDisplayName"]
    """The group's display name."""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Group:
    out: Group = {}  # type: ignore[typeddict-item]
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    else:
        out["group_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> Group:
    out: Group = {}  # type: ignore[typeddict-item]
    if data.get("groupId") is not None:
        out["group_id"] = data["groupId"]
    else:
        out["group_id"] = ""
    if data.get("name") is not None:
        out["name"] = data["name"]
    return out

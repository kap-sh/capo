"""Generated from Smithy shape ``com.amazonaws.directconnect#ResiliencyGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.owner_account
    import capo_direct_connect.types.resiliency_group_arn
    import capo_direct_connect.types.resiliency_group_id
    import capo_direct_connect.types.resiliency_group_name
    import capo_direct_connect.types.resiliency_group_state
    import capo_direct_connect.types.resiliency_group_type
    import capo_direct_connect.types.tag_list


class ResiliencyGroup(TypedDict, closed=True):
    resiliency_group_id: NotRequired[
        "capo_direct_connect.types.resiliency_group_id.ResiliencyGroupId"
    ]
    """<p>The ID of the resiliency group.</p>"""
    resiliency_group_arn: NotRequired[
        "capo_direct_connect.types.resiliency_group_arn.ResiliencyGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the resiliency group.</p>"""
    resiliency_group_name: NotRequired[
        "capo_direct_connect.types.resiliency_group_name.ResiliencyGroupName"
    ]
    """<p>The name of the resiliency group.</p>"""
    resiliency_group_type: NotRequired[
        "capo_direct_connect.types.resiliency_group_type.ResiliencyGroupType"
    ]
    """<p>The type of the resiliency group. The valid value is <code>Managed</code>.</p>"""
    owner_account: NotRequired["capo_direct_connect.types.owner_account.OwnerAccount"]
    """<p>The ID of the Amazon Web Services account that owns the resiliency group.</p>"""
    state: NotRequired[
        "capo_direct_connect.types.resiliency_group_state.ResiliencyGroupState"
    ]
    """<p>The state of the resiliency group. The valid values are <code>pending</code>, <code>available</code>, <code>deleting</code>, and <code>deleted</code>.</p>"""
    tags: NotRequired["capo_direct_connect.types.tag_list.TagList"]
    """<p>The tags associated with the resiliency group.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResiliencyGroup:
    out: ResiliencyGroup = {}  # type: ignore[typeddict-item]
    if data.get("resiliencyGroupId") is not None:
        out["resiliency_group_id"] = data["resiliencyGroupId"]
    if data.get("resiliencyGroupArn") is not None:
        out["resiliency_group_arn"] = data["resiliencyGroupArn"]
    if data.get("resiliencyGroupName") is not None:
        out["resiliency_group_name"] = data["resiliencyGroupName"]
    if data.get("resiliencyGroupType") is not None:
        import capo_direct_connect.types.resiliency_group_type

        out["resiliency_group_type"] = (
            capo_direct_connect.types.resiliency_group_type._deserialize_aws_json_1_1(
                data["resiliencyGroupType"]
            )
        )
    if data.get("ownerAccount") is not None:
        out["owner_account"] = data["ownerAccount"]
    if data.get("state") is not None:
        import capo_direct_connect.types.resiliency_group_state

        out["state"] = (
            capo_direct_connect.types.resiliency_group_state._deserialize_aws_json_1_1(
                data["state"]
            )
        )
    if data.get("tags") is not None:
        import capo_direct_connect.types.tag_list

        out["tags"] = capo_direct_connect.types.tag_list._deserialize_aws_json_1_1(
            data["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ResiliencyGroup:
    out: ResiliencyGroup = {}  # type: ignore[typeddict-item]
    if data.get("resiliencyGroupId") is not None:
        out["resiliency_group_id"] = data["resiliencyGroupId"]
    if data.get("resiliencyGroupArn") is not None:
        out["resiliency_group_arn"] = data["resiliencyGroupArn"]
    if data.get("resiliencyGroupName") is not None:
        out["resiliency_group_name"] = data["resiliencyGroupName"]
    if data.get("resiliencyGroupType") is not None:
        import capo_direct_connect.types.resiliency_group_type

        out["resiliency_group_type"] = (
            capo_direct_connect.types.resiliency_group_type._deserialize_cbor(
                data["resiliencyGroupType"]
            )
        )
    if data.get("ownerAccount") is not None:
        out["owner_account"] = data["ownerAccount"]
    if data.get("state") is not None:
        import capo_direct_connect.types.resiliency_group_state

        out["state"] = (
            capo_direct_connect.types.resiliency_group_state._deserialize_cbor(
                data["state"]
            )
        )
    if data.get("tags") is not None:
        import capo_direct_connect.types.tag_list

        out["tags"] = capo_direct_connect.types.tag_list._deserialize_cbor(data["tags"])
    return out

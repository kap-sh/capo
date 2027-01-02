"""Generated from Smithy shape ``com.amazonaws.directconnect#UpdateResiliencyGroupRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.idempotency_token
    import capo_direct_connect.types.resiliency_group_id
    import capo_direct_connect.types.resiliency_group_name


class UpdateResiliencyGroupRequest(TypedDict, closed=True):
    resiliency_group_id: (
        "capo_direct_connect.types.resiliency_group_id.ResiliencyGroupId"
    )
    """<p>The ID of the resiliency group.</p>"""
    resiliency_group_name: (
        "capo_direct_connect.types.resiliency_group_name.ResiliencyGroupName"
    )
    """<p>The new name of the resiliency group.</p>"""
    client_token: NotRequired[
        "capo_direct_connect.types.idempotency_token.IdempotencyToken"
    ]
    """<p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: UpdateResiliencyGroupRequest) -> dict:
    out: dict = {}
    out["resiliencyGroupId"] = value["resiliency_group_id"]
    out["resiliencyGroupName"] = value["resiliency_group_name"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateResiliencyGroupRequest) -> dict:
    out: dict = {}
    out["resiliencyGroupId"] = value["resiliency_group_id"]
    out["resiliencyGroupName"] = value["resiliency_group_name"]
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out

"""Generated from Smithy shape ``com.amazonaws.fms#PutProtocolsListResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fms.types.protocols_list_data
    import capo_fms.types.resource_arn


class PutProtocolsListResponse(TypedDict, closed=True):
    protocols_list: NotRequired["capo_fms.types.protocols_list_data.ProtocolsListData"]
    """<p>The details of the Firewall Manager protocols list.</p>"""
    protocols_list_arn: NotRequired["capo_fms.types.resource_arn.ResourceArn"]
    """<p>The Amazon Resource Name (ARN) of the protocols list.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutProtocolsListResponse:
    out: PutProtocolsListResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProtocolsList") is not None:
        import capo_fms.types.protocols_list_data

        out["protocols_list"] = (
            capo_fms.types.protocols_list_data._deserialize_aws_json_1_1(
                data["ProtocolsList"]
            )
        )
    if data.get("ProtocolsListArn") is not None:
        out["protocols_list_arn"] = data["ProtocolsListArn"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> PutProtocolsListResponse:
    out: PutProtocolsListResponse = {}  # type: ignore[typeddict-item]
    if data.get("ProtocolsList") is not None:
        import capo_fms.types.protocols_list_data

        out["protocols_list"] = capo_fms.types.protocols_list_data._deserialize_cbor(
            data["ProtocolsList"]
        )
    if data.get("ProtocolsListArn") is not None:
        out["protocols_list_arn"] = data["ProtocolsListArn"]
    return out

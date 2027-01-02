"""Generated from Smithy shape ``com.amazonaws.directconnect#DescribeTagsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_direct_connect.types.resource_arn_list


class DescribeTagsRequest(TypedDict, closed=True):
    resource_arns: "capo_direct_connect.types.resource_arn_list.ResourceArnList"
    """<p>The Amazon Resource Names (ARNs) of the resources.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeTagsRequest) -> dict:
    out: dict = {}
    import capo_direct_connect.types.resource_arn_list

    out["resourceArns"] = (
        capo_direct_connect.types.resource_arn_list._serialize_aws_json_1_1(
            value["resource_arns"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeTagsRequest) -> dict:
    out: dict = {}
    import capo_direct_connect.types.resource_arn_list

    out["resourceArns"] = capo_direct_connect.types.resource_arn_list._serialize_cbor(
        value["resource_arns"]
    )
    return out

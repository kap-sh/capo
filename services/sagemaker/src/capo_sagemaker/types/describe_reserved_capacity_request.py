"""Generated from Smithy shape ``com.amazonaws.sagemaker#DescribeReservedCapacityRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.reserved_capacity_arn


class DescribeReservedCapacityRequest(TypedDict, closed=True):
    reserved_capacity_arn: NotRequired[
        "capo_sagemaker.types.reserved_capacity_arn.ReservedCapacityArn"
    ]
    """<p>ARN of the reserved capacity to describe.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeReservedCapacityRequest) -> dict:
    out: dict = {}
    if "reserved_capacity_arn" in value:
        out["ReservedCapacityArn"] = value["reserved_capacity_arn"]
    return out

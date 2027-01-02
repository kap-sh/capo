"""Generated from Smithy shape ``com.amazonaws.datasync#DescribeLocationFsxOntapRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.location_arn


class DescribeLocationFsxOntapRequest(TypedDict, closed=True):
    location_arn: "capo_datasync.types.location_arn.LocationArn"
    """<p>Specifies the Amazon Resource Name (ARN) of the FSx for ONTAP file system location that you want information about.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeLocationFsxOntapRequest) -> dict:
    out: dict = {}
    out["LocationArn"] = value["location_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeLocationFsxOntapRequest) -> dict:
    out: dict = {}
    out["LocationArn"] = value["location_arn"]
    return out

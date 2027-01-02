"""Generated from Smithy shape ``com.amazonaws.datasync#DescribeLocationEfsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_datasync.types.location_arn


class DescribeLocationEfsRequest(TypedDict, closed=True):
    location_arn: "capo_datasync.types.location_arn.LocationArn"
    """<p>The Amazon Resource Name (ARN) of the Amazon EFS file system location that you want information about.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeLocationEfsRequest) -> dict:
    out: dict = {}
    out["LocationArn"] = value["location_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeLocationEfsRequest) -> dict:
    out: dict = {}
    out["LocationArn"] = value["location_arn"]
    return out

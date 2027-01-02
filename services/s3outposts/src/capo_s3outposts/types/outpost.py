"""Generated from Smithy shape ``com.amazonaws.s3outposts#Outpost``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_s3outposts.types.aws_account_id
    import capo_s3outposts.types.capacity_in_bytes
    import capo_s3outposts.types.outpost_arn
    import capo_s3outposts.types.outpost_id
    import capo_s3outposts.types.s3_outpost_arn


class Outpost(TypedDict, closed=True):
    outpost_arn: NotRequired["capo_s3outposts.types.outpost_arn.OutpostArn"]
    """<p>Specifies the unique Amazon Resource Name (ARN) for the outpost.</p>"""
    s3_outpost_arn: NotRequired["capo_s3outposts.types.s3_outpost_arn.S3OutpostArn"]
    """<p>Specifies the unique S3 on Outposts ARN for use with Resource Access Manager (RAM).</p>"""
    outpost_id: NotRequired["capo_s3outposts.types.outpost_id.OutpostId"]
    """<p>Specifies the unique identifier for the outpost.</p>"""
    owner_id: NotRequired["capo_s3outposts.types.aws_account_id.AwsAccountId"]
    """<p>Returns the Amazon Web Services account ID of the outpost owner. Useful for comparing owned versus shared outposts.</p>"""
    capacity_in_bytes: "capo_s3outposts.types.capacity_in_bytes.CapacityInBytes"
    """<p>The Amazon S3 capacity of the outpost in bytes.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Outpost:
    out: Outpost = {}  # type: ignore[typeddict-item]
    if data.get("OutpostArn") is not None:
        out["outpost_arn"] = data["OutpostArn"]
    if data.get("S3OutpostArn") is not None:
        out["s3_outpost_arn"] = data["S3OutpostArn"]
    if data.get("OutpostId") is not None:
        out["outpost_id"] = data["OutpostId"]
    if data.get("OwnerId") is not None:
        out["owner_id"] = data["OwnerId"]
    if data.get("CapacityInBytes") is not None:
        out["capacity_in_bytes"] = data["CapacityInBytes"]
    else:
        out["capacity_in_bytes"] = 0
    return out

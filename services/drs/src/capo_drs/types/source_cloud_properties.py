"""Generated from Smithy shape ``com.amazonaws.drs#SourceCloudProperties``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_drs.types.account_id
    import capo_drs.types.aws_availability_zone
    import capo_drs.types.aws_region
    import capo_drs.types.outpost_arn


class SourceCloudProperties(TypedDict, closed=True):
    origin_account_id: NotRequired["capo_drs.types.account_id.AccountID"]
    """<p>AWS Account ID for an EC2-originated Source Server.</p>"""
    origin_region: NotRequired["capo_drs.types.aws_region.AwsRegion"]
    """<p>AWS Region for an EC2-originated Source Server.</p>"""
    origin_availability_zone: NotRequired[
        "capo_drs.types.aws_availability_zone.AwsAvailabilityZone"
    ]
    """<p>AWS Availability Zone for an EC2-originated Source Server.</p>"""
    source_outpost_arn: NotRequired["capo_drs.types.outpost_arn.OutpostARN"]
    """<p>The ARN of the source Outpost</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> SourceCloudProperties:
    out: SourceCloudProperties = {}  # type: ignore[typeddict-item]
    if data.get("originAccountID") is not None:
        out["origin_account_id"] = data["originAccountID"]
    if data.get("originRegion") is not None:
        out["origin_region"] = data["originRegion"]
    if data.get("originAvailabilityZone") is not None:
        out["origin_availability_zone"] = data["originAvailabilityZone"]
    if data.get("sourceOutpostArn") is not None:
        out["source_outpost_arn"] = data["sourceOutpostArn"]
    return out

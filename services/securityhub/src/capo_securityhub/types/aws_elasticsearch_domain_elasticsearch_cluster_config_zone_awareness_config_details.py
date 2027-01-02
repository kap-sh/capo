"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsElasticsearchDomainElasticsearchClusterConfigZoneAwarenessConfigDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer


class AwsElasticsearchDomainElasticsearchClusterConfigZoneAwarenessConfigDetails(
    TypedDict, closed=True
):
    availability_zone_count: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>he number of Availability Zones that the domain uses. Valid values are 2 and 3. The default is 2.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsElasticsearchDomainElasticsearchClusterConfigZoneAwarenessConfigDetails,
) -> dict:
    out: dict = {}
    if "availability_zone_count" in value:
        out["AvailabilityZoneCount"] = value["availability_zone_count"]
    return out


def _deserialize_json(
    data: dict,
) -> AwsElasticsearchDomainElasticsearchClusterConfigZoneAwarenessConfigDetails:
    out: AwsElasticsearchDomainElasticsearchClusterConfigZoneAwarenessConfigDetails = {}  # type: ignore[typeddict-item]
    if data.get("AvailabilityZoneCount") is not None:
        out["availability_zone_count"] = data["AvailabilityZoneCount"]
    return out

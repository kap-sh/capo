"""Generated from Smithy shape ``com.amazonaws.lightsail#ResourceLocation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.region_name
    import capo_lightsail.types.string


class ResourceLocation(TypedDict, closed=True):
    availability_zone: NotRequired["capo_lightsail.types.string.string"]
    """<p>The Availability Zone. Follows the format <code>us-east-2a</code> (case-sensitive).</p>"""
    region_name: NotRequired["capo_lightsail.types.region_name.RegionName"]
    """<p>The Amazon Web Services Region name.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceLocation:
    out: ResourceLocation = {}  # type: ignore[typeddict-item]
    if data.get("availabilityZone") is not None:
        out["availability_zone"] = data["availabilityZone"]
    if data.get("regionName") is not None:
        import capo_lightsail.types.region_name

        out["region_name"] = capo_lightsail.types.region_name._deserialize_aws_json_1_1(
            data["regionName"]
        )
    return out

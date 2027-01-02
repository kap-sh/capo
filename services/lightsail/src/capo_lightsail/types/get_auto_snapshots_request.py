"""Generated from Smithy shape ``com.amazonaws.lightsail#GetAutoSnapshotsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.resource_name


class GetAutoSnapshotsRequest(TypedDict, closed=True):
    resource_name: "capo_lightsail.types.resource_name.ResourceName"
    """<p>The name of the source instance or disk from which to get automatic snapshot information.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetAutoSnapshotsRequest) -> dict:
    out: dict = {}
    out["resourceName"] = value["resource_name"]
    return out

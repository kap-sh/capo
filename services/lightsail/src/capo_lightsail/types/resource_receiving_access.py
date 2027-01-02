"""Generated from Smithy shape ``com.amazonaws.lightsail#ResourceReceivingAccess``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lightsail.types.non_empty_string


class ResourceReceivingAccess(TypedDict, closed=True):
    name: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The name of the Lightsail instance.</p>"""
    resource_type: NotRequired["capo_lightsail.types.non_empty_string.NonEmptyString"]
    """<p>The Lightsail resource type (for example, <code>Instance</code>).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResourceReceivingAccess:
    out: ResourceReceivingAccess = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("resourceType") is not None:
        out["resource_type"] = data["resourceType"]
    return out

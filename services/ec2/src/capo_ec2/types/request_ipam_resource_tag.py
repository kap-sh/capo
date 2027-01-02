"""Generated from Smithy shape ``com.amazonaws.ec2#RequestIpamResourceTag``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class RequestIpamResourceTag(TypedDict, closed=True):
    key: NotRequired["capo_ec2.types.string.String"]
    """<p>The key of a tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless of the tag value.</p>"""
    value: NotRequired["capo_ec2.types.string.String"]
    """<p>The value for the tag.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: RequestIpamResourceTag, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "key" in value:
        pairs.append((f"{key_prefix}Key", str(value["key"])))
    if "value" in value:
        pairs.append((f"{key_prefix}Value", str(value["value"])))

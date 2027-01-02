"""Generated from Smithy shape ``com.amazonaws.ec2#AddIpamOperatingRegion``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class AddIpamOperatingRegion(TypedDict, closed=True):
    region_name: NotRequired["capo_ec2.types.string.String"]
    """<p>The name of the operating Region.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: AddIpamOperatingRegion, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "region_name" in value:
        pairs.append((f"{key_prefix}RegionName", str(value["region_name"])))

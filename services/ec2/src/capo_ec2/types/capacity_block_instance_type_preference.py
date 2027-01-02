"""Generated from Smithy shape ``com.amazonaws.ec2#CapacityBlockInstanceTypePreference``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.string


class CapacityBlockInstanceTypePreference(TypedDict, closed=True):
    instance_type: NotRequired["capo_ec2.types.string.String"]
    """<p>The instance type to consider in the Capacity Block search.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: CapacityBlockInstanceTypePreference,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "instance_type" in value:
        pairs.append((f"{key_prefix}InstanceType", str(value["instance_type"])))

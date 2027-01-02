"""Generated from Smithy shape ``com.amazonaws.ec2#FastLaunchSnapshotConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.integer


class FastLaunchSnapshotConfigurationRequest(TypedDict, closed=True):
    target_resource_count: NotRequired["capo_ec2.types.integer.Integer"]
    """<p>The number of pre-provisioned snapshots to keep on hand for a Windows fast launch enabled AMI.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: FastLaunchSnapshotConfigurationRequest,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "target_resource_count" in value:
        pairs.append(
            (f"{key_prefix}TargetResourceCount", str(value["target_resource_count"]))
        )

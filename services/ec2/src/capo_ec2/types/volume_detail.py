"""Generated from Smithy shape ``com.amazonaws.ec2#VolumeDetail``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.long


class VolumeDetail(TypedDict, closed=True):
    size: NotRequired["capo_ec2.types.long.Long"]
    """<p>The size of the volume, in GiB.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: VolumeDetail, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "size" in value:
        pairs.append((f"{key_prefix}Size", str(value["size"])))

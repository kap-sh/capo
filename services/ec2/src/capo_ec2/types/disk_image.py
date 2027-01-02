"""Generated from Smithy shape ``com.amazonaws.ec2#DiskImage``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ec2.types.disk_image_detail
    import capo_ec2.types.string
    import capo_ec2.types.volume_detail


class DiskImage(TypedDict, closed=True):
    description: NotRequired["capo_ec2.types.string.String"]
    """<p>A description of the disk image.</p>"""
    image: NotRequired["capo_ec2.types.disk_image_detail.DiskImageDetail"]
    """<p>Information about the disk image.</p>"""
    volume: NotRequired["capo_ec2.types.volume_detail.VolumeDetail"]
    """<p>Information about the volume.</p>"""


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DiskImage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "description" in value:
        pairs.append((f"{key_prefix}Description", str(value["description"])))
    if "image" in value:
        import capo_ec2.types.disk_image_detail

        capo_ec2.types.disk_image_detail._serialize_ec2_query(
            value["image"], pairs, f"{key_prefix}Image"
        )
    if "volume" in value:
        import capo_ec2.types.volume_detail

        capo_ec2.types.volume_detail._serialize_ec2_query(
            value["volume"], pairs, f"{key_prefix}Volume"
        )


def _redact_sensitive(value: DiskImage) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "image" in value:
        import capo_ec2.types.disk_image_detail

        out["image"] = capo_ec2.types.disk_image_detail._redact_sensitive(
            value["image"]
        )
    return out

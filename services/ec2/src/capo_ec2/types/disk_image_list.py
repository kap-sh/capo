"""Generated from Smithy shape ``com.amazonaws.ec2#DiskImageList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.disk_image

DiskImageList: TypeAlias = list["capo_ec2.types.disk_image.DiskImage"]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: DiskImageList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.disk_image

        capo_ec2.types.disk_image._serialize_ec2_query(item, pairs, f"{prefix}.{n}")


def _redact_sensitive(value: DiskImageList) -> list[Any]:
    import capo_ec2.types.disk_image

    return [capo_ec2.types.disk_image._redact_sensitive(item) for item in value]

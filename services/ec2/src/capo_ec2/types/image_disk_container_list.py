"""Generated from Smithy shape ``com.amazonaws.ec2#ImageDiskContainerList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ec2.types.image_disk_container

ImageDiskContainerList: TypeAlias = list[
    "capo_ec2.types.image_disk_container.ImageDiskContainer"
]


# --- ec2Query ser/de ---
def serialize_ec2_query(
    value: ImageDiskContainerList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        import capo_ec2.types.image_disk_container

        capo_ec2.types.image_disk_container.serialize_ec2_query(
            item, pairs, f"{prefix}.{n}"
        )


def redact_sensitive(value: ImageDiskContainerList) -> list[Any]:
    import capo_ec2.types.image_disk_container

    return [
        capo_ec2.types.image_disk_container.redact_sensitive(item) for item in value
    ]

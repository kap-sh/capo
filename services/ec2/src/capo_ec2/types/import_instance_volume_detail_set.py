"""Generated from Smithy shape ``com.amazonaws.ec2#ImportInstanceVolumeDetailSet``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.import_instance_volume_detail_item

ImportInstanceVolumeDetailSet: TypeAlias = list[
    "capo_ec2.types.import_instance_volume_detail_item.ImportInstanceVolumeDetailItem"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> ImportInstanceVolumeDetailSet:
    import capo_ec2.types.import_instance_volume_detail_item

    out: ImportInstanceVolumeDetailSet = []
    for child in el.findall("item"):
        out.append(
            capo_ec2.types.import_instance_volume_detail_item._deserialize_ec2_query(
                child
            )
        )
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> ImportInstanceVolumeDetailSet:
    import capo_ec2.types.import_instance_volume_detail_item

    out: ImportInstanceVolumeDetailSet = []
    for child in parent.findall(tag):
        out.append(
            capo_ec2.types.import_instance_volume_detail_item._deserialize_ec2_query(
                child
            )
        )
    return out


def _redact_sensitive(value: ImportInstanceVolumeDetailSet) -> list[Any]:
    import capo_ec2.types.import_instance_volume_detail_item

    return [
        capo_ec2.types.import_instance_volume_detail_item._redact_sensitive(item)
        for item in value
    ]

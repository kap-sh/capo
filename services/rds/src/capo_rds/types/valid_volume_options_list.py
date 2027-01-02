"""Generated from Smithy shape ``com.amazonaws.rds#ValidVolumeOptionsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_rds._protocol.xml import Element

if TYPE_CHECKING:
    import capo_rds.types.valid_volume_options

ValidVolumeOptionsList: TypeAlias = list[
    "capo_rds.types.valid_volume_options.ValidVolumeOptions"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ValidVolumeOptionsList:
    import capo_rds.types.valid_volume_options

    out: ValidVolumeOptionsList = []
    for child in el.findall("member"):
        out.append(capo_rds.types.valid_volume_options._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ValidVolumeOptionsList:
    import capo_rds.types.valid_volume_options

    out: ValidVolumeOptionsList = []
    for child in parent.findall(tag):
        out.append(capo_rds.types.valid_volume_options._deserialize_query(child))
    return out

"""Generated from Smithy shape ``com.amazonaws.neptune#ValidUpgradeTargetList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.upgrade_target

ValidUpgradeTargetList: TypeAlias = list[
    "capo_neptune.types.upgrade_target.UpgradeTarget"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ValidUpgradeTargetList:
    import capo_neptune.types.upgrade_target

    out: ValidUpgradeTargetList = []
    for child in el.findall("UpgradeTarget"):
        out.append(capo_neptune.types.upgrade_target._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ValidUpgradeTargetList:
    import capo_neptune.types.upgrade_target

    out: ValidUpgradeTargetList = []
    for child in parent.findall(tag):
        out.append(capo_neptune.types.upgrade_target._deserialize_query(child))
    return out

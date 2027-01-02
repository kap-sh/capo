"""Generated from Smithy shape ``com.amazonaws.redshift#EligibleTracksToUpdateList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.update_target

EligibleTracksToUpdateList: TypeAlias = list[
    "capo_redshift.types.update_target.UpdateTarget"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> EligibleTracksToUpdateList:
    import capo_redshift.types.update_target

    out: EligibleTracksToUpdateList = []
    for child in el.findall("UpdateTarget"):
        out.append(capo_redshift.types.update_target._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> EligibleTracksToUpdateList:
    import capo_redshift.types.update_target

    out: EligibleTracksToUpdateList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.update_target._deserialize_query(child))
    return out

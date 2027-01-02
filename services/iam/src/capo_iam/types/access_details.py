"""Generated from Smithy shape ``com.amazonaws.iam#AccessDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.access_detail

AccessDetails: TypeAlias = list["capo_iam.types.access_detail.AccessDetail"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AccessDetails:
    import capo_iam.types.access_detail

    out: AccessDetails = []
    for child in el.findall("member"):
        out.append(capo_iam.types.access_detail._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> AccessDetails:
    import capo_iam.types.access_detail

    out: AccessDetails = []
    for child in parent.findall(tag):
        out.append(capo_iam.types.access_detail._deserialize_query(child))
    return out

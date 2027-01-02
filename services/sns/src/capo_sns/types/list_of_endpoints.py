"""Generated from Smithy shape ``com.amazonaws.sns#ListOfEndpoints``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_sns._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sns.types.endpoint

ListOfEndpoints: TypeAlias = list["capo_sns.types.endpoint.Endpoint"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ListOfEndpoints:
    import capo_sns.types.endpoint

    out: ListOfEndpoints = []
    for child in el.findall("member"):
        out.append(capo_sns.types.endpoint._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ListOfEndpoints:
    import capo_sns.types.endpoint

    out: ListOfEndpoints = []
    for child in parent.findall(tag):
        out.append(capo_sns.types.endpoint._deserialize_query(child))
    return out

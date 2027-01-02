"""Generated from Smithy shape ``com.amazonaws.sns#TopicsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_sns._protocol.xml import Element

if TYPE_CHECKING:
    import capo_sns.types.topic

TopicsList: TypeAlias = list["capo_sns.types.topic.Topic"]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> TopicsList:
    import capo_sns.types.topic

    out: TopicsList = []
    for child in el.findall("member"):
        out.append(capo_sns.types.topic._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> TopicsList:
    import capo_sns.types.topic

    out: TopicsList = []
    for child in parent.findall(tag):
        out.append(capo_sns.types.topic._deserialize_query(child))
    return out

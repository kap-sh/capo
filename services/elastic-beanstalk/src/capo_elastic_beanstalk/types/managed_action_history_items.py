"""Generated from Smithy shape ``com.amazonaws.elasticbeanstalk#ManagedActionHistoryItems``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elastic_beanstalk._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_beanstalk.types.managed_action_history_item

ManagedActionHistoryItems: TypeAlias = list[
    "capo_elastic_beanstalk.types.managed_action_history_item.ManagedActionHistoryItem"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> ManagedActionHistoryItems:
    import capo_elastic_beanstalk.types.managed_action_history_item

    out: ManagedActionHistoryItems = []
    for child in el.findall("member"):
        out.append(
            capo_elastic_beanstalk.types.managed_action_history_item._deserialize_query(
                child
            )
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> ManagedActionHistoryItems:
    import capo_elastic_beanstalk.types.managed_action_history_item

    out: ManagedActionHistoryItems = []
    for child in parent.findall(tag):
        out.append(
            capo_elastic_beanstalk.types.managed_action_history_item._deserialize_query(
                child
            )
        )
    return out

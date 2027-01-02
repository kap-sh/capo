"""Generated from Smithy shape ``com.amazonaws.elasticache#UnprocessedUpdateActionList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.unprocessed_update_action

UnprocessedUpdateActionList: TypeAlias = list[
    "capo_elasticache.types.unprocessed_update_action.UnprocessedUpdateAction"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> UnprocessedUpdateActionList:
    import capo_elasticache.types.unprocessed_update_action

    out: UnprocessedUpdateActionList = []
    for child in el.findall("UnprocessedUpdateAction"):
        out.append(
            capo_elasticache.types.unprocessed_update_action._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> UnprocessedUpdateActionList:
    import capo_elasticache.types.unprocessed_update_action

    out: UnprocessedUpdateActionList = []
    for child in parent.findall(tag):
        out.append(
            capo_elasticache.types.unprocessed_update_action._deserialize_query(child)
        )
    return out

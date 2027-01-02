"""Generated from Smithy shape ``com.amazonaws.neptune#OrderableDBInstanceOptionsList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_neptune._protocol.xml import Element

if TYPE_CHECKING:
    import capo_neptune.types.orderable_db_instance_option

OrderableDBInstanceOptionsList: TypeAlias = list[
    "capo_neptune.types.orderable_db_instance_option.OrderableDBInstanceOption"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> OrderableDBInstanceOptionsList:
    import capo_neptune.types.orderable_db_instance_option

    out: OrderableDBInstanceOptionsList = []
    for child in el.findall("OrderableDBInstanceOption"):
        out.append(
            capo_neptune.types.orderable_db_instance_option._deserialize_query(child)
        )
    return out


def _deserialize_query_flat(
    parent: Element, tag: str
) -> OrderableDBInstanceOptionsList:
    import capo_neptune.types.orderable_db_instance_option

    out: OrderableDBInstanceOptionsList = []
    for child in parent.findall(tag):
        out.append(
            capo_neptune.types.orderable_db_instance_option._deserialize_query(child)
        )
    return out

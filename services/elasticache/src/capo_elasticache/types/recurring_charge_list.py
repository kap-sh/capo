"""Generated from Smithy shape ``com.amazonaws.elasticache#RecurringChargeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_elasticache._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elasticache.types.recurring_charge

RecurringChargeList: TypeAlias = list[
    "capo_elasticache.types.recurring_charge.RecurringCharge"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RecurringChargeList:
    import capo_elasticache.types.recurring_charge

    out: RecurringChargeList = []
    for child in el.findall("RecurringCharge"):
        out.append(capo_elasticache.types.recurring_charge._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> RecurringChargeList:
    import capo_elasticache.types.recurring_charge

    out: RecurringChargeList = []
    for child in parent.findall(tag):
        out.append(capo_elasticache.types.recurring_charge._deserialize_query(child))
    return out

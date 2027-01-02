"""Generated from Smithy shape ``com.amazonaws.redshift#RecurringChargeList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_redshift._protocol.xml import Element

if TYPE_CHECKING:
    import capo_redshift.types.recurring_charge

RecurringChargeList: TypeAlias = list[
    "capo_redshift.types.recurring_charge.RecurringCharge"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> RecurringChargeList:
    import capo_redshift.types.recurring_charge

    out: RecurringChargeList = []
    for child in el.findall("RecurringCharge"):
        out.append(capo_redshift.types.recurring_charge._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> RecurringChargeList:
    import capo_redshift.types.recurring_charge

    out: RecurringChargeList = []
    for child in parent.findall(tag):
        out.append(capo_redshift.types.recurring_charge._deserialize_query(child))
    return out

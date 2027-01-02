"""Generated from Smithy shape ``com.amazonaws.ec2#MetricValueSet``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.metric_value

MetricValueSet: TypeAlias = list["capo_ec2.types.metric_value.MetricValue"]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> MetricValueSet:
    import capo_ec2.types.metric_value

    out: MetricValueSet = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.metric_value._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(parent: Element, tag: str) -> MetricValueSet:
    import capo_ec2.types.metric_value

    out: MetricValueSet = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.metric_value._deserialize_ec2_query(child))
    return out

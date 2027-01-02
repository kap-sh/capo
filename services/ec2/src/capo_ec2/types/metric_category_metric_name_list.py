"""Generated from Smithy shape ``com.amazonaws.ec2#MetricCategoryMetricNameList``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.metric_category_metric_name

MetricCategoryMetricNameList: TypeAlias = list[
    "capo_ec2.types.metric_category_metric_name.MetricCategoryMetricName"
]


# --- ec2Query ser/de ---
def _serialize_ec2_query(
    value: MetricCategoryMetricNameList, pairs: list[tuple[str, str]], prefix: str
) -> None:
    if not value:
        return
    for n, item in enumerate(value, 1):
        pairs.append((f"{prefix}.{n}", str(item)))


def _deserialize_ec2_query(el: Element) -> MetricCategoryMetricNameList:
    out: MetricCategoryMetricNameList = []
    for child in el.findall("item"):
        out.append(str(child.text or ""))
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> MetricCategoryMetricNameList:
    out: MetricCategoryMetricNameList = []
    for child in parent.findall(tag):
        out.append(str(child.text or ""))
    return out

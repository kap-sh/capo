"""Generated from Smithy shape ``com.amazonaws.ec2#DescribeConversionTaskList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from capo_ec2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_ec2.types.conversion_task

DescribeConversionTaskList: TypeAlias = list[
    "capo_ec2.types.conversion_task.ConversionTask"
]


# --- ec2Query ser/de ---
def _deserialize_ec2_query(el: Element) -> DescribeConversionTaskList:
    import capo_ec2.types.conversion_task

    out: DescribeConversionTaskList = []
    for child in el.findall("item"):
        out.append(capo_ec2.types.conversion_task._deserialize_ec2_query(child))
    return out


def _deserialize_ec2_query_flat(
    parent: Element, tag: str
) -> DescribeConversionTaskList:
    import capo_ec2.types.conversion_task

    out: DescribeConversionTaskList = []
    for child in parent.findall(tag):
        out.append(capo_ec2.types.conversion_task._deserialize_ec2_query(child))
    return out


def _redact_sensitive(value: DescribeConversionTaskList) -> list[Any]:
    import capo_ec2.types.conversion_task

    return [capo_ec2.types.conversion_task._redact_sensitive(item) for item in value]

"""Generated from Smithy shape ``com.amazonaws.autoscaling#AdjustmentTypes``."""

from typing import TYPE_CHECKING, TypeAlias

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.adjustment_type

AdjustmentTypes: TypeAlias = list[
    "capo_auto_scaling.types.adjustment_type.AdjustmentType"
]


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> AdjustmentTypes:
    import capo_auto_scaling.types.adjustment_type

    out: AdjustmentTypes = []
    for child in el.findall("member"):
        out.append(capo_auto_scaling.types.adjustment_type._deserialize_query(child))
    return out


def _deserialize_query_flat(parent: Element, tag: str) -> AdjustmentTypes:
    import capo_auto_scaling.types.adjustment_type

    out: AdjustmentTypes = []
    for child in parent.findall(tag):
        out.append(capo_auto_scaling.types.adjustment_type._deserialize_query(child))
    return out

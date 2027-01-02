"""Generated from Smithy shape ``com.amazonaws.autoscaling#DescribeAdjustmentTypesAnswer``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_auto_scaling._protocol.xml import Element

if TYPE_CHECKING:
    import capo_auto_scaling.types.adjustment_types


class DescribeAdjustmentTypesAnswer(TypedDict, closed=True):
    adjustment_types: NotRequired[
        "capo_auto_scaling.types.adjustment_types.AdjustmentTypes"
    ]
    """<p>The policy adjustment types.</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeAdjustmentTypesAnswer:
    out: DescribeAdjustmentTypesAnswer = {}  # type: ignore[typeddict-item]
    child_adjustment_types = el.find("AdjustmentTypes")
    if child_adjustment_types is not None:
        import capo_auto_scaling.types.adjustment_types

        out["adjustment_types"] = (
            capo_auto_scaling.types.adjustment_types._deserialize_query(
                child_adjustment_types
            )
        )
    return out

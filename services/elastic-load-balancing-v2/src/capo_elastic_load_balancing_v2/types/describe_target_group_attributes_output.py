"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#DescribeTargetGroupAttributesOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_elastic_load_balancing_v2._protocol.xml import Element

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.target_group_attributes


class DescribeTargetGroupAttributesOutput(TypedDict, closed=True):
    attributes: NotRequired[
        "capo_elastic_load_balancing_v2.types.target_group_attributes.TargetGroupAttributes"
    ]
    """<p>Information about the target group attributes</p>"""


# --- awsQuery ser/de ---
def _deserialize_query(el: Element) -> DescribeTargetGroupAttributesOutput:
    out: DescribeTargetGroupAttributesOutput = {}  # type: ignore[typeddict-item]
    child_attributes = el.find("Attributes")
    if child_attributes is not None:
        import capo_elastic_load_balancing_v2.types.target_group_attributes

        out["attributes"] = (
            capo_elastic_load_balancing_v2.types.target_group_attributes._deserialize_query(
                child_attributes
            )
        )
    return out

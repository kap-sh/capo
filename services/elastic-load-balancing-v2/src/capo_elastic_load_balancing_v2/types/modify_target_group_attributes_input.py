"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ModifyTargetGroupAttributesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.target_group_arn
    import capo_elastic_load_balancing_v2.types.target_group_attributes


class ModifyTargetGroupAttributesInput(TypedDict, closed=True):
    target_group_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.target_group_arn.TargetGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the target group.</p>"""
    attributes: NotRequired[
        "capo_elastic_load_balancing_v2.types.target_group_attributes.TargetGroupAttributes"
    ]
    """<p>The target group attributes.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyTargetGroupAttributesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "target_group_arn" in value:
        pairs.append((f"{key_prefix}TargetGroupArn", str(value["target_group_arn"])))
    if "attributes" in value:
        import capo_elastic_load_balancing_v2.types.target_group_attributes

        capo_elastic_load_balancing_v2.types.target_group_attributes._serialize_query(
            value["attributes"], pairs, f"{key_prefix}Attributes"
        )

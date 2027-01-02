"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#RegisterTargetsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.target_descriptions
    import capo_elastic_load_balancing_v2.types.target_group_arn


class RegisterTargetsInput(TypedDict, closed=True):
    target_group_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.target_group_arn.TargetGroupArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the target group.</p>"""
    targets: NotRequired[
        "capo_elastic_load_balancing_v2.types.target_descriptions.TargetDescriptions"
    ]
    """<p>The targets.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RegisterTargetsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "target_group_arn" in value:
        pairs.append((f"{key_prefix}TargetGroupArn", str(value["target_group_arn"])))
    if "targets" in value:
        import capo_elastic_load_balancing_v2.types.target_descriptions

        capo_elastic_load_balancing_v2.types.target_descriptions._serialize_query(
            value["targets"], pairs, f"{key_prefix}Targets"
        )

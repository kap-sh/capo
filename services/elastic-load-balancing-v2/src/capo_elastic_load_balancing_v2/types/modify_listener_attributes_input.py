"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#ModifyListenerAttributesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.listener_arn
    import capo_elastic_load_balancing_v2.types.listener_attributes


class ModifyListenerAttributesInput(TypedDict, closed=True):
    listener_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.listener_arn.ListenerArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the listener.</p>"""
    attributes: NotRequired[
        "capo_elastic_load_balancing_v2.types.listener_attributes.ListenerAttributes"
    ]
    """<p>The listener attributes.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: ModifyListenerAttributesInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "listener_arn" in value:
        pairs.append((f"{key_prefix}ListenerArn", str(value["listener_arn"])))
    if "attributes" in value:
        import capo_elastic_load_balancing_v2.types.listener_attributes

        capo_elastic_load_balancing_v2.types.listener_attributes._serialize_query(
            value["attributes"], pairs, f"{key_prefix}Attributes"
        )

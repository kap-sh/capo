"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#GetResourcePolicyInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.resource_arn


class GetResourcePolicyInput(TypedDict, closed=True):
    resource_arn: NotRequired[
        "capo_elastic_load_balancing_v2.types.resource_arn.ResourceArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: GetResourcePolicyInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_arn" in value:
        pairs.append((f"{key_prefix}ResourceArn", str(value["resource_arn"])))

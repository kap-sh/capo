"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#DescribeTagsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.resource_arns


class DescribeTagsInput(TypedDict, closed=True):
    resource_arns: NotRequired[
        "capo_elastic_load_balancing_v2.types.resource_arns.ResourceArns"
    ]
    """<p>The Amazon Resource Names (ARN) of the resources. You can specify up to 20 resources in a single call.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeTagsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_arns" in value:
        import capo_elastic_load_balancing_v2.types.resource_arns

        capo_elastic_load_balancing_v2.types.resource_arns._serialize_query(
            value["resource_arns"], pairs, f"{key_prefix}ResourceArns"
        )

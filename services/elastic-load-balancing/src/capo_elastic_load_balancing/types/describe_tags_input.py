"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#DescribeTagsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.load_balancer_names_max20


class DescribeTagsInput(TypedDict, closed=True):
    load_balancer_names: "capo_elastic_load_balancing.types.load_balancer_names_max20.LoadBalancerNamesMax20"
    """<p>The names of the load balancers.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DescribeTagsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_elastic_load_balancing.types.load_balancer_names_max20

    capo_elastic_load_balancing.types.load_balancer_names_max20._serialize_query(
        value["load_balancer_names"], pairs, f"{key_prefix}LoadBalancerNames"
    )

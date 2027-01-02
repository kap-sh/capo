"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#AddTagsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.load_balancer_names
    import capo_elastic_load_balancing.types.tag_list


class AddTagsInput(TypedDict, closed=True):
    load_balancer_names: (
        "capo_elastic_load_balancing.types.load_balancer_names.LoadBalancerNames"
    )
    """<p>The name of the load balancer. You can specify one load balancer only.</p>"""
    tags: "capo_elastic_load_balancing.types.tag_list.TagList"
    """<p>The tags.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AddTagsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_elastic_load_balancing.types.load_balancer_names

    capo_elastic_load_balancing.types.load_balancer_names._serialize_query(
        value["load_balancer_names"], pairs, f"{key_prefix}LoadBalancerNames"
    )
    import capo_elastic_load_balancing.types.tag_list

    capo_elastic_load_balancing.types.tag_list._serialize_query(
        value["tags"], pairs, f"{key_prefix}Tags"
    )

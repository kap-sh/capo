"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancing#RemoveTagsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing.types.load_balancer_names
    import capo_elastic_load_balancing.types.tag_key_list


class RemoveTagsInput(TypedDict, closed=True):
    load_balancer_names: (
        "capo_elastic_load_balancing.types.load_balancer_names.LoadBalancerNames"
    )
    """<p>The name of the load balancer. You can specify a maximum of one load balancer name.</p>"""
    tags: "capo_elastic_load_balancing.types.tag_key_list.TagKeyList"
    """<p>The list of tag keys to remove.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RemoveTagsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_elastic_load_balancing.types.load_balancer_names

    capo_elastic_load_balancing.types.load_balancer_names._serialize_query(
        value["load_balancer_names"], pairs, f"{key_prefix}LoadBalancerNames"
    )
    import capo_elastic_load_balancing.types.tag_key_list

    capo_elastic_load_balancing.types.tag_key_list._serialize_query(
        value["tags"], pairs, f"{key_prefix}Tags"
    )

"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#AddTagsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.resource_arns
    import capo_elastic_load_balancing_v2.types.tag_list


class AddTagsInput(TypedDict, closed=True):
    resource_arns: NotRequired[
        "capo_elastic_load_balancing_v2.types.resource_arns.ResourceArns"
    ]
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tags: NotRequired["capo_elastic_load_balancing_v2.types.tag_list.TagList"]
    """<p>The tags.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: AddTagsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_arns" in value:
        import capo_elastic_load_balancing_v2.types.resource_arns

        capo_elastic_load_balancing_v2.types.resource_arns._serialize_query(
            value["resource_arns"], pairs, f"{key_prefix}ResourceArns"
        )
    if "tags" in value:
        import capo_elastic_load_balancing_v2.types.tag_list

        capo_elastic_load_balancing_v2.types.tag_list._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )

"""Generated from Smithy shape ``com.amazonaws.elasticloadbalancingv2#RemoveTagsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_elastic_load_balancing_v2.types.resource_arns
    import capo_elastic_load_balancing_v2.types.tag_keys


class RemoveTagsInput(TypedDict, closed=True):
    resource_arns: NotRequired[
        "capo_elastic_load_balancing_v2.types.resource_arns.ResourceArns"
    ]
    """<p>The Amazon Resource Name (ARN) of the resource.</p>"""
    tag_keys: NotRequired["capo_elastic_load_balancing_v2.types.tag_keys.TagKeys"]
    """<p>The tag keys for the tags to remove.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: RemoveTagsInput, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_arns" in value:
        import capo_elastic_load_balancing_v2.types.resource_arns

        capo_elastic_load_balancing_v2.types.resource_arns._serialize_query(
            value["resource_arns"], pairs, f"{key_prefix}ResourceArns"
        )
    if "tag_keys" in value:
        import capo_elastic_load_balancing_v2.types.tag_keys

        capo_elastic_load_balancing_v2.types.tag_keys._serialize_query(
            value["tag_keys"], pairs, f"{key_prefix}TagKeys"
        )

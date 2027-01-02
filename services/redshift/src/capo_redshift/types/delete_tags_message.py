"""Generated from Smithy shape ``com.amazonaws.redshift#DeleteTagsMessage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift.types.string
    import capo_redshift.types.tag_key_list


class DeleteTagsMessage(TypedDict, closed=True):
    resource_name: NotRequired["capo_redshift.types.string.String"]
    """<p>The Amazon Resource Name (ARN) from which you want to remove the tag or tags. For example, <code>arn:aws:redshift:us-east-2:123456789:cluster:t1</code>. </p>"""
    tag_keys: NotRequired["capo_redshift.types.tag_key_list.TagKeyList"]
    """<p>The tag key that you want to delete.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteTagsMessage, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "resource_name" in value:
        pairs.append((f"{key_prefix}ResourceName", str(value["resource_name"])))
    if "tag_keys" in value:
        import capo_redshift.types.tag_key_list

        capo_redshift.types.tag_key_list._serialize_query(
            value["tag_keys"], pairs, f"{key_prefix}TagKeys"
        )

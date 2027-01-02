"""Generated from Smithy shape ``com.amazonaws.autoscaling#DeleteTagsType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_auto_scaling.types.tags


class DeleteTagsType(TypedDict, closed=True):
    tags: NotRequired["capo_auto_scaling.types.tags.Tags"]
    """<p>One or more tags.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: DeleteTagsType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "tags" in value:
        import capo_auto_scaling.types.tags

        capo_auto_scaling.types.tags._serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )

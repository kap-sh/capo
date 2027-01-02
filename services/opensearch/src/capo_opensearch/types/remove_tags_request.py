"""Generated from Smithy shape ``com.amazonaws.opensearch#RemoveTagsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_opensearch.types.arn
    import capo_opensearch.types.string_list


class RemoveTagsRequest(TypedDict, closed=True):
    arn: "capo_opensearch.types.arn.ARN"
    """<p>The Amazon Resource Name (ARN) of the domain, data source, or application from which you want to delete the specified tags.</p>"""
    tag_keys: "capo_opensearch.types.string_list.StringList"
    """<p>The list of tag keys to remove from the domain, data source, or application.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: RemoveTagsRequest) -> dict:
    out: dict = {}
    out["ARN"] = value["arn"]
    import capo_opensearch.types.string_list

    out["TagKeys"] = capo_opensearch.types.string_list._serialize_json(
        value["tag_keys"]
    )
    return out

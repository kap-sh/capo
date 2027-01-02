"""Generated from Smithy shape ``com.amazonaws.glue#ListEntitiesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.entity_list
    import capo_glue.types.next_token


class ListEntitiesResponse(TypedDict, closed=True):
    entities: NotRequired["capo_glue.types.entity_list.EntityList"]
    """<p>A list of <code>Entity</code> objects.</p>"""
    next_token: NotRequired["capo_glue.types.next_token.NextToken"]
    """<p>A continuation token, present if the current segment is not the last.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListEntitiesResponse:
    out: ListEntitiesResponse = {}  # type: ignore[typeddict-item]
    if data.get("Entities") is not None:
        import capo_glue.types.entity_list

        out["entities"] = capo_glue.types.entity_list._deserialize_aws_json_1_1(
            data["Entities"]
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

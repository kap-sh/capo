"""Generated from Smithy shape ``com.amazonaws.personalize#ListSchemasResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_personalize.types.next_token
    import capo_personalize.types.schemas


class ListSchemasResponse(TypedDict, closed=True):
    schemas: NotRequired["capo_personalize.types.schemas.Schemas"]
    """<p>A list of schemas.</p>"""
    next_token: NotRequired["capo_personalize.types.next_token.NextToken"]
    """<p>A token used to get the next set of schemas (if they exist).</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListSchemasResponse:
    out: ListSchemasResponse = {}  # type: ignore[typeddict-item]
    if data.get("schemas") is not None:
        import capo_personalize.types.schemas

        out["schemas"] = capo_personalize.types.schemas._deserialize_aws_json_1_1(
            data["schemas"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

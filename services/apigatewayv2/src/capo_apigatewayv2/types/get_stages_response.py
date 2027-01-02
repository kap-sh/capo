"""Generated from Smithy shape ``com.amazonaws.apigatewayv2#GetStagesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_apigatewayv2.types.__list_of_stage
    import capo_apigatewayv2.types.next_token


class GetStagesResponse(TypedDict, closed=True):
    items: NotRequired["capo_apigatewayv2.types.__list_of_stage.__listOfStage"]
    """<p>The elements from this collection.</p>"""
    next_token: NotRequired["capo_apigatewayv2.types.next_token.NextToken"]
    """<p>The next page of elements from this collection. Not valid for the last element of the collection.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetStagesResponse:
    out: GetStagesResponse = {}  # type: ignore[typeddict-item]
    if data.get("items") is not None:
        import capo_apigatewayv2.types.__list_of_stage

        out["items"] = capo_apigatewayv2.types.__list_of_stage._deserialize_json(
            data["items"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

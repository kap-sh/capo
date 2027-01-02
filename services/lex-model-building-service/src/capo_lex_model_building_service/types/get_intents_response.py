"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#GetIntentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.intent_metadata_list
    import capo_lex_model_building_service.types.next_token


class GetIntentsResponse(TypedDict, closed=True):
    intents: NotRequired[
        "capo_lex_model_building_service.types.intent_metadata_list.IntentMetadataList"
    ]
    """<p>An array of <code>Intent</code> objects. For more information, see <a>PutBot</a>.</p>"""
    next_token: NotRequired[
        "capo_lex_model_building_service.types.next_token.NextToken"
    ]
    """<p>If the response is truncated, the response includes a pagination token that you can specify in your next request to fetch the next page of intents. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetIntentsResponse:
    out: GetIntentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("intents") is not None:
        import capo_lex_model_building_service.types.intent_metadata_list

        out["intents"] = (
            capo_lex_model_building_service.types.intent_metadata_list._deserialize_json(
                data["intents"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

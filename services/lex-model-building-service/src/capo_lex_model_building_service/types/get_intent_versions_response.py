"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#GetIntentVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.intent_metadata_list
    import capo_lex_model_building_service.types.next_token


class GetIntentVersionsResponse(TypedDict, closed=True):
    intents: NotRequired[
        "capo_lex_model_building_service.types.intent_metadata_list.IntentMetadataList"
    ]
    """<p>An array of <code>IntentMetadata</code> objects, one for each numbered version of the intent plus one for the <code>$LATEST</code> version.</p>"""
    next_token: NotRequired[
        "capo_lex_model_building_service.types.next_token.NextToken"
    ]
    """<p>A pagination token for fetching the next page of intent versions. If the response to this call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of versions, specify the pagination token in the next request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetIntentVersionsResponse:
    out: GetIntentVersionsResponse = {}  # type: ignore[typeddict-item]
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

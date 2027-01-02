"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#GetBuiltinIntentsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.builtin_intent_metadata_list
    import capo_lex_model_building_service.types.next_token


class GetBuiltinIntentsResponse(TypedDict, closed=True):
    intents: NotRequired[
        "capo_lex_model_building_service.types.builtin_intent_metadata_list.BuiltinIntentMetadataList"
    ]
    """<p>An array of <code>builtinIntentMetadata</code> objects, one for each intent in the response.</p>"""
    next_token: NotRequired[
        "capo_lex_model_building_service.types.next_token.NextToken"
    ]
    """<p>A pagination token that fetches the next page of intents. If the response to this API call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of intents, specify the pagination token in the next request.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBuiltinIntentsResponse:
    out: GetBuiltinIntentsResponse = {}  # type: ignore[typeddict-item]
    if data.get("intents") is not None:
        import capo_lex_model_building_service.types.builtin_intent_metadata_list

        out["intents"] = (
            capo_lex_model_building_service.types.builtin_intent_metadata_list._deserialize_json(
                data["intents"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

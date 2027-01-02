"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#GetBotVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.bot_metadata_list
    import capo_lex_model_building_service.types.next_token


class GetBotVersionsResponse(TypedDict, closed=True):
    bots: NotRequired[
        "capo_lex_model_building_service.types.bot_metadata_list.BotMetadataList"
    ]
    """<p>An array of <code>BotMetadata</code> objects, one for each numbered version of the bot plus one for the <code>$LATEST</code> version.</p>"""
    next_token: NotRequired[
        "capo_lex_model_building_service.types.next_token.NextToken"
    ]
    """<p>A pagination token for fetching the next page of bot versions. If the response to this call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of versions, specify the pagination token in the next request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBotVersionsResponse:
    out: GetBotVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("bots") is not None:
        import capo_lex_model_building_service.types.bot_metadata_list

        out["bots"] = (
            capo_lex_model_building_service.types.bot_metadata_list._deserialize_json(
                data["bots"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

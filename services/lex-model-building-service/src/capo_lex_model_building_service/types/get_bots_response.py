"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#GetBotsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.bot_metadata_list
    import capo_lex_model_building_service.types.next_token


class GetBotsResponse(TypedDict, closed=True):
    bots: NotRequired[
        "capo_lex_model_building_service.types.bot_metadata_list.BotMetadataList"
    ]
    """<p>An array of <code>botMetadata</code> objects, with one entry for each bot. </p>"""
    next_token: NotRequired[
        "capo_lex_model_building_service.types.next_token.NextToken"
    ]
    """<p>If the response is truncated, it includes a pagination token that you can specify in your next request to fetch the next page of bots. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetBotsResponse:
    out: GetBotsResponse = {}  # type: ignore[typeddict-item]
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

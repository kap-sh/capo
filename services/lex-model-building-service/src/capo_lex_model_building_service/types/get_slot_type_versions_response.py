"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#GetSlotTypeVersionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.next_token
    import capo_lex_model_building_service.types.slot_type_metadata_list


class GetSlotTypeVersionsResponse(TypedDict, closed=True):
    slot_types: NotRequired[
        "capo_lex_model_building_service.types.slot_type_metadata_list.SlotTypeMetadataList"
    ]
    """<p>An array of <code>SlotTypeMetadata</code> objects, one for each numbered version of the slot type plus one for the <code>$LATEST</code> version.</p>"""
    next_token: NotRequired[
        "capo_lex_model_building_service.types.next_token.NextToken"
    ]
    """<p>A pagination token for fetching the next page of slot type versions. If the response to this call is truncated, Amazon Lex returns a pagination token in the response. To fetch the next page of versions, specify the pagination token in the next request. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSlotTypeVersionsResponse:
    out: GetSlotTypeVersionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("slotTypes") is not None:
        import capo_lex_model_building_service.types.slot_type_metadata_list

        out["slot_types"] = (
            capo_lex_model_building_service.types.slot_type_metadata_list._deserialize_json(
                data["slotTypes"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

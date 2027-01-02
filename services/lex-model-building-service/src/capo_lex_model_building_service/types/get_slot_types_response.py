"""Generated from Smithy shape ``com.amazonaws.lexmodelbuildingservice#GetSlotTypesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lex_model_building_service.types.next_token
    import capo_lex_model_building_service.types.slot_type_metadata_list


class GetSlotTypesResponse(TypedDict, closed=True):
    slot_types: NotRequired[
        "capo_lex_model_building_service.types.slot_type_metadata_list.SlotTypeMetadataList"
    ]
    """<p>An array of objects, one for each slot type, that provides information such as the name of the slot type, the version, and a description.</p>"""
    next_token: NotRequired[
        "capo_lex_model_building_service.types.next_token.NextToken"
    ]
    """<p>If the response is truncated, it includes a pagination token that you can specify in your next request to fetch the next page of slot types.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetSlotTypesResponse:
    out: GetSlotTypesResponse = {}  # type: ignore[typeddict-item]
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

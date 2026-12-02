"""Generated from Smithy shape ``com.amazonaws.appmonetization#GetThirdPartyCostResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.third_party_cost_item


class GetThirdPartyCostResponse(TypedDict, closed=True):
    item: "capo_appmonetization.types.third_party_cost_item.ThirdPartyCostItem"
    """The requested third-party cost."""


# --- restJson1 ser/de ---
def serialize_json(value: GetThirdPartyCostResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.third_party_cost_item

    out["item"] = capo_appmonetization.types.third_party_cost_item.serialize_json(
        value["item"]
    )
    return out


def deserialize_json(data: dict) -> GetThirdPartyCostResponse:
    out: GetThirdPartyCostResponse = {}  # type: ignore[typeddict-item]
    if data.get("item") is not None:
        import capo_appmonetization.types.third_party_cost_item

        out["item"] = capo_appmonetization.types.third_party_cost_item.deserialize_json(
            data["item"]
        )
    else:
        raise DeserializationError("GetThirdPartyCostResponse.item required")
    return out

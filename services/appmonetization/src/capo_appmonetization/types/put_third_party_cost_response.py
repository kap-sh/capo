"""Generated from Smithy shape ``com.amazonaws.appmonetization#PutThirdPartyCostResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.third_party_cost_item


class PutThirdPartyCostResponse(TypedDict, closed=True):
    item: "capo_appmonetization.types.third_party_cost_item.ThirdPartyCostItem"
    """The third-party cost that was created or updated."""


# --- restJson1 ser/de ---
def serialize_json(value: PutThirdPartyCostResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.third_party_cost_item

    out["item"] = capo_appmonetization.types.third_party_cost_item.serialize_json(
        value["item"]
    )
    return out


def deserialize_json(data: dict) -> PutThirdPartyCostResponse:
    out: PutThirdPartyCostResponse = {}  # type: ignore[typeddict-item]
    if data.get("item") is not None:
        import capo_appmonetization.types.third_party_cost_item

        out["item"] = capo_appmonetization.types.third_party_cost_item.deserialize_json(
            data["item"]
        )
    else:
        raise DeserializationError("PutThirdPartyCostResponse.item required")
    return out

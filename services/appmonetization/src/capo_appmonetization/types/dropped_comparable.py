"""Generated from Smithy shape ``com.amazonaws.appmonetization#DroppedComparable``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_appmonetization.errors import DeserializationError

if TYPE_CHECKING:
    import capo_appmonetization.types.comparable_name
    import capo_appmonetization.types.price
    import capo_appmonetization.types.recommendation_text


class DroppedComparable(TypedDict, closed=True):
    name: "capo_appmonetization.types.comparable_name.ComparableName"
    """Name of the comparable app."""
    price: "capo_appmonetization.types.price.Price"
    """The comparable app's price."""
    reason: "capo_appmonetization.types.recommendation_text.RecommendationText"
    """Why the comparable app was not used."""


# --- restJson1 ser/de ---
def serialize_json(value: DroppedComparable) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    import capo_appmonetization.types.price

    out["price"] = capo_appmonetization.types.price.serialize_json(value["price"])
    out["reason"] = value["reason"]
    return out


def deserialize_json(data: dict) -> DroppedComparable:
    out: DroppedComparable = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("price") is not None:
        import capo_appmonetization.types.price

        out["price"] = capo_appmonetization.types.price.deserialize_json(data["price"])
    else:
        raise DeserializationError("DroppedComparable.price required")
    if data.get("reason") is not None:
        out["reason"] = data["reason"]
    else:
        out["reason"] = ""
    return out


def redact_sensitive(value: DroppedComparable) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "reason" in value:
        out["reason"] = "*** Sensitive Data Redacted ***"
    return out

"""Generated from Smithy shape ``com.amazonaws.appmonetization#ThirdPartyCostItem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.cost_value
    import capo_appmonetization.types.currency
    import capo_appmonetization.types.third_party_cost_description
    import capo_appmonetization.types.third_party_cost_frequency
    import capo_appmonetization.types.third_party_cost_id
    import capo_appmonetization.types.third_party_cost_label
    import capo_appmonetization.types.third_party_cost_month
    import capo_appmonetization.types.timestamp


class ThirdPartyCostItem(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the cost belongs to."""
    cost_id: "capo_appmonetization.types.third_party_cost_id.ThirdPartyCostId"
    """The ID of the cost."""
    label: "capo_appmonetization.types.third_party_cost_label.ThirdPartyCostLabel"
    """A human-readable label for the cost (for example, "Anthropic API")."""
    amount: "capo_appmonetization.types.cost_value.CostValue"
    """The flat monthly amount as a decimal string (for example, "12.50")."""
    frequency: (
        "capo_appmonetization.types.third_party_cost_frequency.ThirdPartyCostFrequency"
    )
    """How often the cost recurs. MONTHLY is the only value today."""
    currency: "capo_appmonetization.types.currency.Currency"
    """The currency of the amount. USD is the only supported currency."""
    description: NotRequired[
        "capo_appmonetization.types.third_party_cost_description.ThirdPartyCostDescription"
    ]
    """A free-form description of the cost."""
    effective_from: NotRequired[
        "capo_appmonetization.types.third_party_cost_month.ThirdPartyCostMonth"
    ]
    """First month (YYYY-MM) the cost applies in. Absent means the cost has no start month."""
    effective_to: NotRequired[
        "capo_appmonetization.types.third_party_cost_month.ThirdPartyCostMonth"
    ]
    """Last month (YYYY-MM) the cost applies in. Absent means the cost has no end month."""
    created_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The time the cost was created."""
    updated_at: "capo_appmonetization.types.timestamp.Timestamp"
    """The time the cost was last updated."""


# --- restJson1 ser/de ---
def serialize_json(value: ThirdPartyCostItem) -> dict:
    out: dict = {}
    out["appId"] = value["app_id"]
    out["costId"] = value["cost_id"]
    out["label"] = value["label"]
    out["amount"] = value["amount"]
    import capo_appmonetization.types.third_party_cost_frequency

    out["frequency"] = (
        capo_appmonetization.types.third_party_cost_frequency.serialize_json(
            value["frequency"]
        )
    )
    import capo_appmonetization.types.currency

    out["currency"] = capo_appmonetization.types.currency.serialize_json(
        value["currency"]
    )
    if "description" in value:
        out["description"] = value["description"]
    if "effective_from" in value:
        out["effectiveFrom"] = value["effective_from"]
    if "effective_to" in value:
        out["effectiveTo"] = value["effective_to"]
    import capo_appmonetization.types.timestamp

    out["createdAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["created_at"]
    )
    import capo_appmonetization.types.timestamp

    out["updatedAt"] = capo_appmonetization.types.timestamp.serialize_json(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> ThirdPartyCostItem:
    out: ThirdPartyCostItem = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("costId") is not None:
        out["cost_id"] = data["costId"]
    else:
        out["cost_id"] = ""
    if data.get("label") is not None:
        out["label"] = data["label"]
    else:
        out["label"] = ""
    if data.get("amount") is not None:
        out["amount"] = data["amount"]
    else:
        out["amount"] = ""
    if data.get("frequency") is not None:
        import capo_appmonetization.types.third_party_cost_frequency

        out["frequency"] = (
            capo_appmonetization.types.third_party_cost_frequency.deserialize_json(
                data["frequency"]
            )
        )
    else:
        import typing

        out["frequency"] = typing.cast(
            "capo_appmonetization.types.third_party_cost_frequency.ThirdPartyCostFrequency",
            "",
        )
    if data.get("currency") is not None:
        import capo_appmonetization.types.currency

        out["currency"] = capo_appmonetization.types.currency.deserialize_json(
            data["currency"]
        )
    else:
        import typing

        out["currency"] = typing.cast(
            "capo_appmonetization.types.currency.Currency", ""
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("effectiveFrom") is not None:
        out["effective_from"] = data["effectiveFrom"]
    if data.get("effectiveTo") is not None:
        out["effective_to"] = data["effectiveTo"]
    if data.get("createdAt") is not None:
        import capo_appmonetization.types.timestamp

        out["created_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import capo_appmonetization.types.timestamp

        out["updated_at"] = capo_appmonetization.types.timestamp.deserialize_json(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out

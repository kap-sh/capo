"""Generated from Smithy shape ``com.amazonaws.appmonetization#PutThirdPartyCostRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.app_id
    import capo_appmonetization.types.client_token
    import capo_appmonetization.types.cost_value
    import capo_appmonetization.types.currency
    import capo_appmonetization.types.third_party_cost_description
    import capo_appmonetization.types.third_party_cost_frequency
    import capo_appmonetization.types.third_party_cost_id
    import capo_appmonetization.types.third_party_cost_label
    import capo_appmonetization.types.third_party_cost_month


class PutThirdPartyCostRequest(TypedDict, closed=True):
    app_id: "capo_appmonetization.types.app_id.AppId"
    """The ID of the app the cost belongs to."""
    cost_id: NotRequired[
        "capo_appmonetization.types.third_party_cost_id.ThirdPartyCostId"
    ]
    """The ID of the cost. Omit it to create a new cost, or supply an existing cost ID to update that cost in place."""
    label: "capo_appmonetization.types.third_party_cost_label.ThirdPartyCostLabel"
    """A human-readable label for the cost (for example, "Anthropic API")."""
    amount: "capo_appmonetization.types.cost_value.CostValue"
    """A flat monthly amount as a decimal string (for example, "12.50")."""
    frequency: NotRequired[
        "capo_appmonetization.types.third_party_cost_frequency.ThirdPartyCostFrequency"
    ]
    """How often the cost recurs. MONTHLY is the only value today."""
    currency: NotRequired["capo_appmonetization.types.currency.Currency"]
    """The currency of the amount. Defaults to USD when omitted (USD is the only supported currency)."""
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
    """Last month (YYYY-MM) the cost applies in. Absent means the cost has no end month. When both are present, effectiveFrom must not be after effectiveTo."""
    client_token: NotRequired["capo_appmonetization.types.client_token.ClientToken"]
    """AWS App Monetization does not use this value for this operation. To retry without creating a duplicate cost, pass the `costId` returned by the first call."""


# --- restJson1 ser/de ---
def serialize_json(value: PutThirdPartyCostRequest) -> dict:
    out: dict = {}
    if "cost_id" in value:
        out["costId"] = value["cost_id"]
    out["label"] = value["label"]
    out["amount"] = value["amount"]
    if "frequency" in value:
        import capo_appmonetization.types.third_party_cost_frequency

        out["frequency"] = (
            capo_appmonetization.types.third_party_cost_frequency.serialize_json(
                value["frequency"]
            )
        )
    if "currency" in value:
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
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_json(data: dict) -> PutThirdPartyCostRequest:
    out: PutThirdPartyCostRequest = {}  # type: ignore[typeddict-item]
    if data.get("appId") is not None:
        out["app_id"] = data["appId"]
    else:
        out["app_id"] = ""
    if data.get("costId") is not None:
        out["cost_id"] = data["costId"]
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
    if data.get("currency") is not None:
        import capo_appmonetization.types.currency

        out["currency"] = capo_appmonetization.types.currency.deserialize_json(
            data["currency"]
        )
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("effectiveFrom") is not None:
        out["effective_from"] = data["effectiveFrom"]
    if data.get("effectiveTo") is not None:
        out["effective_to"] = data["effectiveTo"]
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out

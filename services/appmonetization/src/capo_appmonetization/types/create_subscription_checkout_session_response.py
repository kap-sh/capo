"""Generated from Smithy shape ``com.amazonaws.appmonetization#CreateSubscriptionCheckoutSessionResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.checkout_outcome


class CreateSubscriptionCheckoutSessionResponse(TypedDict, closed=True):
    outcome: "capo_appmonetization.types.checkout_outcome.CheckoutOutcome"
    """The outcome of the request. Exactly one member of the union is set."""


# --- restJson1 ser/de ---
def serialize_json(value: CreateSubscriptionCheckoutSessionResponse) -> dict:
    out: dict = {}
    import capo_appmonetization.types.checkout_outcome

    out["outcome"] = capo_appmonetization.types.checkout_outcome.serialize_json(
        value["outcome"]
    )
    return out


def deserialize_json(data: dict) -> CreateSubscriptionCheckoutSessionResponse:
    out: CreateSubscriptionCheckoutSessionResponse = {}  # type: ignore[typeddict-item]
    if data.get("outcome") is not None:
        import capo_appmonetization.types.checkout_outcome

        out["outcome"] = capo_appmonetization.types.checkout_outcome.deserialize_json(
            data["outcome"]
        )
    else:
        out["outcome"] = {"$unknown": {"name": ""}}
    return out


def redact_sensitive(
    value: CreateSubscriptionCheckoutSessionResponse,
) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "outcome" in value:
        import capo_appmonetization.types.checkout_outcome

        out["outcome"] = capo_appmonetization.types.checkout_outcome.redact_sensitive(
            value["outcome"]
        )
    return out

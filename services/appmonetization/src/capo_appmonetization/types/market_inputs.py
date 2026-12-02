"""Generated from Smithy shape ``com.amazonaws.appmonetization#MarketInputs``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appmonetization.types.checkout_drop_off
    import capo_appmonetization.types.customer_type_list
    import capo_appmonetization.types.expected_users
    import capo_appmonetization.types.measured_conversion


class MarketInputs(TypedDict, closed=True):
    expected_users: NotRequired[
        "capo_appmonetization.types.expected_users.ExpectedUsers"
    ]
    """Market size: the number of potential customers, meaning people who have the problem the app solves and would consider paying for a tool to solve it. Paying users are this number times the modeled paying share. Do not count installs, sign-ups or people who would only try the app. It changes paying users, cost to serve and the verdict, and the price only when fixed cost per paying user decides it. Defaults to the service's pre-launch benchmark."""
    measured_conversion: NotRequired[
        "capo_appmonetization.types.measured_conversion.MeasuredConversion"
    ]
    """For a deployed app: how many of its users pay today. It takes effect when at least 30 users pay; with fewer, it is ignored with no error and the segment's benchmark conversion is used. `payingUsers` must not exceed `users`. Used only without a value estimate (no action has `minutesSaved`, `moneySaved` or `valuePerUse`, and there is no experiential estimate, see `valueKind`): then paying users are the market size (`expectedUsers`, or its benchmark) times `payingUsers` / `users` instead of times the segment's benchmark conversion, which sets the fixed and Free-plan cost per paying user behind the cost-based price, the Free plan's quota (or a trial instead), and the what-if results in `planOptions.evaluatedPlanPrices`. With a value estimate the modeled demand sets the paying share, and the measured conversion is shown in the rendered text but not used. Absent: the segment's benchmark conversion."""
    customer_types: NotRequired[
        "capo_appmonetization.types.customer_type_list.CustomerTypeList"
    ]
    """The types of customer who use the app, from one to three, each with its share of users and how its usage and value per use differ from an ordinary user. Absent: one ordinary type."""
    checkout_drop_off: NotRequired[
        "capo_appmonetization.types.checkout_drop_off.CheckoutDropOff"
    ]
    """The developer's own checkout drop-off rates, one per pricing model, in place of the service's benchmarks. A member that is absent keeps its benchmark; `{}` keeps all four. Used only with a value estimate; without one the price does not depend on them. Absent: every benchmark."""


# --- restJson1 ser/de ---
def serialize_json(value: MarketInputs) -> dict:
    out: dict = {}
    if "expected_users" in value:
        out["expectedUsers"] = value["expected_users"]
    if "measured_conversion" in value:
        import capo_appmonetization.types.measured_conversion

        out["measuredConversion"] = (
            capo_appmonetization.types.measured_conversion.serialize_json(
                value["measured_conversion"]
            )
        )
    if "customer_types" in value:
        import capo_appmonetization.types.customer_type_list

        out["customerTypes"] = (
            capo_appmonetization.types.customer_type_list.serialize_json(
                value["customer_types"]
            )
        )
    if "checkout_drop_off" in value:
        import capo_appmonetization.types.checkout_drop_off

        out["checkoutDropOff"] = (
            capo_appmonetization.types.checkout_drop_off.serialize_json(
                value["checkout_drop_off"]
            )
        )
    return out


def deserialize_json(data: dict) -> MarketInputs:
    out: MarketInputs = {}  # type: ignore[typeddict-item]
    if data.get("expectedUsers") is not None:
        out["expected_users"] = data["expectedUsers"]
    if data.get("measuredConversion") is not None:
        import capo_appmonetization.types.measured_conversion

        out["measured_conversion"] = (
            capo_appmonetization.types.measured_conversion.deserialize_json(
                data["measuredConversion"]
            )
        )
    if data.get("customerTypes") is not None:
        import capo_appmonetization.types.customer_type_list

        out["customer_types"] = (
            capo_appmonetization.types.customer_type_list.deserialize_json(
                data["customerTypes"]
            )
        )
    if data.get("checkoutDropOff") is not None:
        import capo_appmonetization.types.checkout_drop_off

        out["checkout_drop_off"] = (
            capo_appmonetization.types.checkout_drop_off.deserialize_json(
                data["checkoutDropOff"]
            )
        )
    return out


def redact_sensitive(value: MarketInputs) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "expected_users" in value:
        out["expected_users"] = "*** Sensitive Data Redacted ***"
    if "measured_conversion" in value:
        out["measured_conversion"] = "*** Sensitive Data Redacted ***"
    if "customer_types" in value:
        import capo_appmonetization.types.customer_type_list

        out["customer_types"] = (
            capo_appmonetization.types.customer_type_list.redact_sensitive(
                value["customer_types"]
            )
        )
    if "checkout_drop_off" in value:
        out["checkout_drop_off"] = "*** Sensitive Data Redacted ***"
    return out

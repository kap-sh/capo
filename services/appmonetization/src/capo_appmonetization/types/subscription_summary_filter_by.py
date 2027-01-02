"""Generated from Smithy shape ``com.amazonaws.appmonetization#SubscriptionSummaryFilterBy``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.filter_values
    import capo_appmonetization.types.subscription_summary_dimension

SubscriptionSummaryFilterBy: TypeAlias = dict[
    "capo_appmonetization.types.subscription_summary_dimension.SubscriptionSummaryDimension",
    "capo_appmonetization.types.filter_values.FilterValues",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: SubscriptionSummaryFilterBy) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_appmonetization.types.filter_values
        import capo_appmonetization.types.subscription_summary_dimension

        out[
            capo_appmonetization.types.subscription_summary_dimension._serialize_json(
                key
            )
        ] = capo_appmonetization.types.filter_values._serialize_json(value)
    return out

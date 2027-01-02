"""Generated from Smithy shape ``com.amazonaws.appmonetization#UsageSummaryFilterBy``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.filter_values
    import capo_appmonetization.types.usage_summary_dimension

UsageSummaryFilterBy: TypeAlias = dict[
    "capo_appmonetization.types.usage_summary_dimension.UsageSummaryDimension",
    "capo_appmonetization.types.filter_values.FilterValues",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: UsageSummaryFilterBy) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_appmonetization.types.filter_values
        import capo_appmonetization.types.usage_summary_dimension

        out[capo_appmonetization.types.usage_summary_dimension._serialize_json(key)] = (
            capo_appmonetization.types.filter_values._serialize_json(value)
        )
    return out

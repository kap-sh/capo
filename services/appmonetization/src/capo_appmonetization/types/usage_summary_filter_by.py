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
def serialize_json(input_to_serialize: UsageSummaryFilterBy) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_appmonetization.types.filter_values
        import capo_appmonetization.types.usage_summary_dimension

        out[capo_appmonetization.types.usage_summary_dimension.serialize_json(key)] = (
            capo_appmonetization.types.filter_values.serialize_json(value)
        )
    return out


def deserialize_json(data: dict) -> UsageSummaryFilterBy:
    out: UsageSummaryFilterBy = {}
    for key, value in data.items():
        import capo_appmonetization.types.usage_summary_dimension

        if value is None:
            continue
        import capo_appmonetization.types.filter_values

        out[
            capo_appmonetization.types.usage_summary_dimension.deserialize_json(key)
        ] = capo_appmonetization.types.filter_values.deserialize_json(value)
    return out

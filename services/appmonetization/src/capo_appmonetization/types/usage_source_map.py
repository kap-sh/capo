"""Generated from Smithy shape ``com.amazonaws.appmonetization#UsageSourceMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appmonetization.types.billable_action_name
    import capo_appmonetization.types.usage_source

UsageSourceMap: TypeAlias = dict[
    "capo_appmonetization.types.billable_action_name.BillableActionName",
    "capo_appmonetization.types.usage_source.UsageSource",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: UsageSourceMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_appmonetization.types.usage_source

        out[key] = capo_appmonetization.types.usage_source._serialize_json(value)
    return out

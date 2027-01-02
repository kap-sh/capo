"""Generated from Smithy shape ``com.amazonaws.signin#Condition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signin.types.condition_values

Condition: TypeAlias = dict["str", "capo_signin.types.condition_values.ConditionValues"]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Condition:
    out: Condition = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_signin.types.condition_values

        out[key] = capo_signin.types.condition_values._deserialize_json(value)
    return out

"""Generated from Smithy shape ``com.amazonaws.signin#ConditionBlock``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signin.types.condition
    import capo_signin.types.condition_type

ConditionBlock: TypeAlias = dict[
    "capo_signin.types.condition_type.ConditionType",
    "capo_signin.types.condition.Condition",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConditionBlock:
    out: ConditionBlock = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_signin.types.condition

        out[key] = capo_signin.types.condition._deserialize_json(value)
    return out

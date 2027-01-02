"""Generated from Smithy shape ``com.amazonaws.quicksight#CreateLimitsProfileRequestResourceLimitsMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_quicksight.types.profile_limit_value
    import capo_quicksight.types.resource_type

CreateLimitsProfileRequestResourceLimitsMap: TypeAlias = dict[
    "capo_quicksight.types.resource_type.ResourceType",
    "capo_quicksight.types.profile_limit_value.ProfileLimitValue",
]


# --- restJson1 ser/de ---
def _serialize_json(
    input_to_serialize: CreateLimitsProfileRequestResourceLimitsMap,
) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_quicksight.types.profile_limit_value
        import capo_quicksight.types.resource_type

        out[capo_quicksight.types.resource_type._serialize_json(key)] = (
            capo_quicksight.types.profile_limit_value._serialize_json(value)
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.customerprofiles#TaskPropertiesMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_customer_profiles.types.operator_properties_keys
    import capo_customer_profiles.types.property

TaskPropertiesMap: TypeAlias = dict[
    "capo_customer_profiles.types.operator_properties_keys.OperatorPropertiesKeys",
    "capo_customer_profiles.types.property.Property",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: TaskPropertiesMap) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_customer_profiles.types.operator_properties_keys

        out[
            capo_customer_profiles.types.operator_properties_keys._serialize_json(key)
        ] = value
    return out

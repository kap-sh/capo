"""Generated from Smithy shape ``com.amazonaws.fis#TargetResourceTypeParameterMap``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_fis.types.target_resource_type_parameter
    import capo_fis.types.target_resource_type_parameter_name

TargetResourceTypeParameterMap: TypeAlias = dict[
    "capo_fis.types.target_resource_type_parameter_name.TargetResourceTypeParameterName",
    "capo_fis.types.target_resource_type_parameter.TargetResourceTypeParameter",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> TargetResourceTypeParameterMap:
    out: TargetResourceTypeParameterMap = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_fis.types.target_resource_type_parameter

        out[key] = capo_fis.types.target_resource_type_parameter._deserialize_json(
            value
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.securityhub#ParameterDefinitions``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string
    import capo_securityhub.types.parameter_definition

ParameterDefinitions: TypeAlias = dict[
    "capo_securityhub.types.non_empty_string.NonEmptyString",
    "capo_securityhub.types.parameter_definition.ParameterDefinition",
]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ParameterDefinitions:
    out: ParameterDefinitions = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_securityhub.types.parameter_definition

        out[key] = capo_securityhub.types.parameter_definition._deserialize_json(value)
    return out

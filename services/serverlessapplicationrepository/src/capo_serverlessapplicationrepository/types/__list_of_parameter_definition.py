"""Generated from Smithy shape ``com.amazonaws.serverlessapplicationrepository#__listOfParameterDefinition``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_serverlessapplicationrepository.types.parameter_definition

__listOfParameterDefinition: TypeAlias = list[
    "capo_serverlessapplicationrepository.types.parameter_definition.ParameterDefinition"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> __listOfParameterDefinition:
    import capo_serverlessapplicationrepository.types.parameter_definition

    out: __listOfParameterDefinition = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_serverlessapplicationrepository.types.parameter_definition._deserialize_json(
                item
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.greengrassv2#ComponentDeploymentSpecifications``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_greengrassv2.types.component_deployment_specification
    import capo_greengrassv2.types.non_empty_string

ComponentDeploymentSpecifications: TypeAlias = dict[
    "capo_greengrassv2.types.non_empty_string.NonEmptyString",
    "capo_greengrassv2.types.component_deployment_specification.ComponentDeploymentSpecification",
]


# --- restJson1 ser/de ---
def _serialize_json(input_to_serialize: ComponentDeploymentSpecifications) -> dict:
    out: dict = {}
    for key, value in input_to_serialize.items():
        import capo_greengrassv2.types.component_deployment_specification

        out[key] = (
            capo_greengrassv2.types.component_deployment_specification._serialize_json(
                value
            )
        )
    return out


def _deserialize_json(data: dict) -> ComponentDeploymentSpecifications:
    out: ComponentDeploymentSpecifications = {}
    for key, value in data.items():
        if value is None:
            continue
        import capo_greengrassv2.types.component_deployment_specification

        out[key] = (
            capo_greengrassv2.types.component_deployment_specification._deserialize_json(
                value
            )
        )
    return out

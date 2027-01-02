"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsEcsServiceServiceRegistriesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_ecs_service_service_registries_details

AwsEcsServiceServiceRegistriesList: TypeAlias = list[
    "capo_securityhub.types.aws_ecs_service_service_registries_details.AwsEcsServiceServiceRegistriesDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsEcsServiceServiceRegistriesList) -> list:
    import capo_securityhub.types.aws_ecs_service_service_registries_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_ecs_service_service_registries_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsEcsServiceServiceRegistriesList:
    import capo_securityhub.types.aws_ecs_service_service_registries_details

    out: AwsEcsServiceServiceRegistriesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_ecs_service_service_registries_details._deserialize_json(
                item
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.workmail#AvailabilityConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workmail.types.availability_configuration

AvailabilityConfigurationList: TypeAlias = list[
    "capo_workmail.types.availability_configuration.AvailabilityConfiguration"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AvailabilityConfigurationList:
    import capo_workmail.types.availability_configuration

    out: AvailabilityConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workmail.types.availability_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out

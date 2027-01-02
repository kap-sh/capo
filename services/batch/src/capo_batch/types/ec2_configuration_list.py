"""Generated from Smithy shape ``com.amazonaws.batch#Ec2ConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_batch.types.ec2_configuration

Ec2ConfigurationList: TypeAlias = list[
    "capo_batch.types.ec2_configuration.Ec2Configuration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: Ec2ConfigurationList) -> list:
    import capo_batch.types.ec2_configuration

    out: list = []
    for item in value:
        out.append(capo_batch.types.ec2_configuration._serialize_json(item))
    return out


def _deserialize_json(data: list) -> Ec2ConfigurationList:
    import capo_batch.types.ec2_configuration

    out: Ec2ConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_batch.types.ec2_configuration._deserialize_json(item))
    return out

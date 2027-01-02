"""Generated from Smithy shape ``com.amazonaws.emr#ConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_emr.types.configuration

ConfigurationList: TypeAlias = list["capo_emr.types.configuration.Configuration"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ConfigurationList) -> list:
    import capo_emr.types.configuration

    out: list = []
    for item in value:
        out.append(capo_emr.types.configuration._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> ConfigurationList:
    import capo_emr.types.configuration

    out: ConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_emr.types.configuration._deserialize_aws_json_1_1(item))
    return out

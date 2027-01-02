"""Generated from Smithy shape ``com.amazonaws.ssm#InstanceInformationList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.instance_information

InstanceInformationList: TypeAlias = list[
    "capo_ssm.types.instance_information.InstanceInformation"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> InstanceInformationList:
    import capo_ssm.types.instance_information

    out: InstanceInformationList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.instance_information._deserialize_aws_json_1_1(item))
    return out


def _redact_sensitive(value: InstanceInformationList) -> list[Any]:
    import capo_ssm.types.instance_information

    return [
        capo_ssm.types.instance_information._redact_sensitive(item) for item in value
    ]

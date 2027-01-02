"""Generated from Smithy shape ``com.amazonaws.ssm#CloudProviderList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.cloud_provider

CloudProviderList: TypeAlias = list["capo_ssm.types.cloud_provider.CloudProvider"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CloudProviderList) -> list:
    import capo_ssm.types.cloud_provider

    out: list = []
    for item in value:
        out.append(capo_ssm.types.cloud_provider._serialize_aws_json_1_1(item))
    return out


def _deserialize_aws_json_1_1(data: list) -> CloudProviderList:
    import capo_ssm.types.cloud_provider

    out: CloudProviderList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_ssm.types.cloud_provider._deserialize_aws_json_1_1(item))
    return out

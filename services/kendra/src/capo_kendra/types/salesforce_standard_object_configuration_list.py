"""Generated from Smithy shape ``com.amazonaws.kendra#SalesforceStandardObjectConfigurationList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_kendra.types.salesforce_standard_object_configuration

SalesforceStandardObjectConfigurationList: TypeAlias = list[
    "capo_kendra.types.salesforce_standard_object_configuration.SalesforceStandardObjectConfiguration"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: SalesforceStandardObjectConfigurationList) -> list:
    import capo_kendra.types.salesforce_standard_object_configuration

    out: list = []
    for item in value:
        out.append(
            capo_kendra.types.salesforce_standard_object_configuration._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> SalesforceStandardObjectConfigurationList:
    import capo_kendra.types.salesforce_standard_object_configuration

    out: SalesforceStandardObjectConfigurationList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_kendra.types.salesforce_standard_object_configuration._deserialize_aws_json_1_1(
                item
            )
        )
    return out

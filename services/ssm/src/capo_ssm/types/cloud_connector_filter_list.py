"""Generated from Smithy shape ``com.amazonaws.ssm#CloudConnectorFilterList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm.types.cloud_connector_filter

CloudConnectorFilterList: TypeAlias = list[
    "capo_ssm.types.cloud_connector_filter.CloudConnectorFilter"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: CloudConnectorFilterList) -> list:
    import capo_ssm.types.cloud_connector_filter

    out: list = []
    for item in value:
        out.append(capo_ssm.types.cloud_connector_filter._serialize_aws_json_1_1(item))
    return out

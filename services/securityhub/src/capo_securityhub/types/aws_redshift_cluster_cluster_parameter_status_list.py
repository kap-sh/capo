"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRedshiftClusterClusterParameterStatusList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_redshift_cluster_cluster_parameter_status

AwsRedshiftClusterClusterParameterStatusList: TypeAlias = list[
    "capo_securityhub.types.aws_redshift_cluster_cluster_parameter_status.AwsRedshiftClusterClusterParameterStatus"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRedshiftClusterClusterParameterStatusList) -> list:
    import capo_securityhub.types.aws_redshift_cluster_cluster_parameter_status

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_redshift_cluster_cluster_parameter_status._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsRedshiftClusterClusterParameterStatusList:
    import capo_securityhub.types.aws_redshift_cluster_cluster_parameter_status

    out: AwsRedshiftClusterClusterParameterStatusList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_redshift_cluster_cluster_parameter_status._deserialize_json(
                item
            )
        )
    return out

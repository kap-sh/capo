"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsRedshiftClusterClusterParameterGroups``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_redshift_cluster_cluster_parameter_group

AwsRedshiftClusterClusterParameterGroups: TypeAlias = list[
    "capo_securityhub.types.aws_redshift_cluster_cluster_parameter_group.AwsRedshiftClusterClusterParameterGroup"
]


# --- restJson1 ser/de ---
def _serialize_json(value: AwsRedshiftClusterClusterParameterGroups) -> list:
    import capo_securityhub.types.aws_redshift_cluster_cluster_parameter_group

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_redshift_cluster_cluster_parameter_group._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(data: list) -> AwsRedshiftClusterClusterParameterGroups:
    import capo_securityhub.types.aws_redshift_cluster_cluster_parameter_group

    out: AwsRedshiftClusterClusterParameterGroups = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_redshift_cluster_cluster_parameter_group._deserialize_json(
                item
            )
        )
    return out

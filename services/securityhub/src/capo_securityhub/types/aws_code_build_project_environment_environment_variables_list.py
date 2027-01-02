"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsCodeBuildProjectEnvironmentEnvironmentVariablesList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityhub.types.aws_code_build_project_environment_environment_variables_details

AwsCodeBuildProjectEnvironmentEnvironmentVariablesList: TypeAlias = list[
    "capo_securityhub.types.aws_code_build_project_environment_environment_variables_details.AwsCodeBuildProjectEnvironmentEnvironmentVariablesDetails"
]


# --- restJson1 ser/de ---
def _serialize_json(
    value: AwsCodeBuildProjectEnvironmentEnvironmentVariablesList,
) -> list:
    import capo_securityhub.types.aws_code_build_project_environment_environment_variables_details

    out: list = []
    for item in value:
        out.append(
            capo_securityhub.types.aws_code_build_project_environment_environment_variables_details._serialize_json(
                item
            )
        )
    return out


def _deserialize_json(
    data: list,
) -> AwsCodeBuildProjectEnvironmentEnvironmentVariablesList:
    import capo_securityhub.types.aws_code_build_project_environment_environment_variables_details

    out: AwsCodeBuildProjectEnvironmentEnvironmentVariablesList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityhub.types.aws_code_build_project_environment_environment_variables_details._deserialize_json(
                item
            )
        )
    return out

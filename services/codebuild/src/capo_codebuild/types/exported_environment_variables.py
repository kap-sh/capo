"""Generated from Smithy shape ``com.amazonaws.codebuild#ExportedEnvironmentVariables``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.exported_environment_variable

ExportedEnvironmentVariables: TypeAlias = list[
    "capo_codebuild.types.exported_environment_variable.ExportedEnvironmentVariable"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> ExportedEnvironmentVariables:
    import capo_codebuild.types.exported_environment_variable

    out: ExportedEnvironmentVariables = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codebuild.types.exported_environment_variable._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> ExportedEnvironmentVariables:
    import capo_codebuild.types.exported_environment_variable

    out: ExportedEnvironmentVariables = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codebuild.types.exported_environment_variable._deserialize_cbor(item)
        )
    return out

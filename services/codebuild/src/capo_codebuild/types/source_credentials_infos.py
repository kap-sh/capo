"""Generated from Smithy shape ``com.amazonaws.codebuild#SourceCredentialsInfos``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.source_credentials_info

SourceCredentialsInfos: TypeAlias = list[
    "capo_codebuild.types.source_credentials_info.SourceCredentialsInfo"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> SourceCredentialsInfos:
    import capo_codebuild.types.source_credentials_info

    out: SourceCredentialsInfos = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codebuild.types.source_credentials_info._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> SourceCredentialsInfos:
    import capo_codebuild.types.source_credentials_info

    out: SourceCredentialsInfos = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.source_credentials_info._deserialize_cbor(item))
    return out

"""Generated from Smithy shape ``com.amazonaws.codebuild#BuildsNotDeleted``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codebuild.types.build_not_deleted

BuildsNotDeleted: TypeAlias = list[
    "capo_codebuild.types.build_not_deleted.BuildNotDeleted"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> BuildsNotDeleted:
    import capo_codebuild.types.build_not_deleted

    out: BuildsNotDeleted = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codebuild.types.build_not_deleted._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> BuildsNotDeleted:
    import capo_codebuild.types.build_not_deleted

    out: BuildsNotDeleted = []
    for item in data:
        if item is None:
            continue
        out.append(capo_codebuild.types.build_not_deleted._deserialize_cbor(item))
    return out

"""Generated from Smithy shape ``com.amazonaws.codepipeline#GitPullRequestEventTypeList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_codepipeline.types.git_pull_request_event_type

GitPullRequestEventTypeList: TypeAlias = list[
    "capo_codepipeline.types.git_pull_request_event_type.GitPullRequestEventType"
]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GitPullRequestEventTypeList) -> list:
    import capo_codepipeline.types.git_pull_request_event_type

    out: list = []
    for item in value:
        out.append(
            capo_codepipeline.types.git_pull_request_event_type._serialize_aws_json_1_1(
                item
            )
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> GitPullRequestEventTypeList:
    import capo_codepipeline.types.git_pull_request_event_type

    out: GitPullRequestEventTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.git_pull_request_event_type._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GitPullRequestEventTypeList) -> list:
    import capo_codepipeline.types.git_pull_request_event_type

    out: list = []
    for item in value:
        out.append(
            capo_codepipeline.types.git_pull_request_event_type._serialize_cbor(item)
        )
    return out


def _deserialize_cbor(data: list) -> GitPullRequestEventTypeList:
    import capo_codepipeline.types.git_pull_request_event_type

    out: GitPullRequestEventTypeList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_codepipeline.types.git_pull_request_event_type._deserialize_cbor(item)
        )
    return out

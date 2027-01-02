"""Generated from Smithy shape ``com.amazonaws.codepipeline#GitBranchFilterCriteria``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codepipeline.types.git_branch_pattern_list


class GitBranchFilterCriteria(TypedDict, closed=True):
    includes: NotRequired[
        "capo_codepipeline.types.git_branch_pattern_list.GitBranchPatternList"
    ]
    """<p>The list of patterns of Git branches that, when a commit is pushed, are to be included as criteria that starts the pipeline.</p>"""
    excludes: NotRequired[
        "capo_codepipeline.types.git_branch_pattern_list.GitBranchPatternList"
    ]
    """<p>The list of patterns of Git branches that, when a commit is pushed, are to be excluded from starting the pipeline.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GitBranchFilterCriteria) -> dict:
    out: dict = {}
    if "includes" in value:
        import capo_codepipeline.types.git_branch_pattern_list

        out["includes"] = (
            capo_codepipeline.types.git_branch_pattern_list._serialize_aws_json_1_1(
                value["includes"]
            )
        )
    if "excludes" in value:
        import capo_codepipeline.types.git_branch_pattern_list

        out["excludes"] = (
            capo_codepipeline.types.git_branch_pattern_list._serialize_aws_json_1_1(
                value["excludes"]
            )
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> GitBranchFilterCriteria:
    out: GitBranchFilterCriteria = {}  # type: ignore[typeddict-item]
    if data.get("includes") is not None:
        import capo_codepipeline.types.git_branch_pattern_list

        out["includes"] = (
            capo_codepipeline.types.git_branch_pattern_list._deserialize_aws_json_1_1(
                data["includes"]
            )
        )
    if data.get("excludes") is not None:
        import capo_codepipeline.types.git_branch_pattern_list

        out["excludes"] = (
            capo_codepipeline.types.git_branch_pattern_list._deserialize_aws_json_1_1(
                data["excludes"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GitBranchFilterCriteria) -> dict:
    out: dict = {}
    if "includes" in value:
        import capo_codepipeline.types.git_branch_pattern_list

        out["includes"] = (
            capo_codepipeline.types.git_branch_pattern_list._serialize_cbor(
                value["includes"]
            )
        )
    if "excludes" in value:
        import capo_codepipeline.types.git_branch_pattern_list

        out["excludes"] = (
            capo_codepipeline.types.git_branch_pattern_list._serialize_cbor(
                value["excludes"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> GitBranchFilterCriteria:
    out: GitBranchFilterCriteria = {}  # type: ignore[typeddict-item]
    if data.get("includes") is not None:
        import capo_codepipeline.types.git_branch_pattern_list

        out["includes"] = (
            capo_codepipeline.types.git_branch_pattern_list._deserialize_cbor(
                data["includes"]
            )
        )
    if data.get("excludes") is not None:
        import capo_codepipeline.types.git_branch_pattern_list

        out["excludes"] = (
            capo_codepipeline.types.git_branch_pattern_list._deserialize_cbor(
                data["excludes"]
            )
        )
    return out

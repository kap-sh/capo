"""Generated from Smithy shape ``com.amazonaws.codecommit#MergeMetadata``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codecommit.types.arn
    import capo_codecommit.types.commit_id
    import capo_codecommit.types.is_merged
    import capo_codecommit.types.merge_option_type_enum


class MergeMetadata(TypedDict, closed=True):
    is_merged: "capo_codecommit.types.is_merged.IsMerged"
    """<p>A Boolean value indicating whether the merge has been made.</p>"""
    merged_by: NotRequired["capo_codecommit.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the user who merged the branches.</p>"""
    merge_commit_id: NotRequired["capo_codecommit.types.commit_id.CommitId"]
    """<p>The commit ID for the merge commit, if any.</p>"""
    merge_option: NotRequired[
        "capo_codecommit.types.merge_option_type_enum.MergeOptionTypeEnum"
    ]
    """<p>The merge strategy used in the merge.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> MergeMetadata:
    out: MergeMetadata = {}  # type: ignore[typeddict-item]
    if data.get("isMerged") is not None:
        out["is_merged"] = data["isMerged"]
    else:
        out["is_merged"] = False
    if data.get("mergedBy") is not None:
        out["merged_by"] = data["mergedBy"]
    if data.get("mergeCommitId") is not None:
        out["merge_commit_id"] = data["mergeCommitId"]
    if data.get("mergeOption") is not None:
        import capo_codecommit.types.merge_option_type_enum

        out["merge_option"] = (
            capo_codecommit.types.merge_option_type_enum._deserialize_aws_json_1_1(
                data["mergeOption"]
            )
        )
    return out

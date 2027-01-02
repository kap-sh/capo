"""Generated from Smithy shape ``com.amazonaws.codebuild#BatchDeleteBuildsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.build_ids
    import capo_codebuild.types.builds_not_deleted


class BatchDeleteBuildsOutput(TypedDict, closed=True):
    builds_deleted: NotRequired["capo_codebuild.types.build_ids.BuildIds"]
    """<p>The IDs of the builds that were successfully deleted.</p>"""
    builds_not_deleted: NotRequired[
        "capo_codebuild.types.builds_not_deleted.BuildsNotDeleted"
    ]
    """<p>Information about any builds that could not be successfully deleted.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> BatchDeleteBuildsOutput:
    out: BatchDeleteBuildsOutput = {}  # type: ignore[typeddict-item]
    if data.get("buildsDeleted") is not None:
        import capo_codebuild.types.build_ids

        out["builds_deleted"] = (
            capo_codebuild.types.build_ids._deserialize_aws_json_1_1(
                data["buildsDeleted"]
            )
        )
    if data.get("buildsNotDeleted") is not None:
        import capo_codebuild.types.builds_not_deleted

        out["builds_not_deleted"] = (
            capo_codebuild.types.builds_not_deleted._deserialize_aws_json_1_1(
                data["buildsNotDeleted"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> BatchDeleteBuildsOutput:
    out: BatchDeleteBuildsOutput = {}  # type: ignore[typeddict-item]
    if data.get("buildsDeleted") is not None:
        import capo_codebuild.types.build_ids

        out["builds_deleted"] = capo_codebuild.types.build_ids._deserialize_cbor(
            data["buildsDeleted"]
        )
    if data.get("buildsNotDeleted") is not None:
        import capo_codebuild.types.builds_not_deleted

        out["builds_not_deleted"] = (
            capo_codebuild.types.builds_not_deleted._deserialize_cbor(
                data["buildsNotDeleted"]
            )
        )
    return out

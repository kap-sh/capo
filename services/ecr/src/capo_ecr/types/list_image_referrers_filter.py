"""Generated from Smithy shape ``com.amazonaws.ecr#ListImageReferrersFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.artifact_status_filter
    import capo_ecr.types.artifact_type_list


class ListImageReferrersFilter(TypedDict, closed=True):
    artifact_types: NotRequired["capo_ecr.types.artifact_type_list.ArtifactTypeList"]
    """<p>The artifact types with which to filter your <a>ListImageReferrers</a> results.</p>"""
    artifact_status: NotRequired[
        "capo_ecr.types.artifact_status_filter.ArtifactStatusFilter"
    ]
    """<p>The artifact status with which to filter your <a>ListImageReferrers</a> results. Valid values are <code>ACTIVE</code>, <code>ARCHIVED</code>, <code>ACTIVATING</code>, or <code>ANY</code>. If not specified, only artifacts with <code>ACTIVE</code> status are returned.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListImageReferrersFilter) -> dict:
    out: dict = {}
    if "artifact_types" in value:
        import capo_ecr.types.artifact_type_list

        out["artifactTypes"] = (
            capo_ecr.types.artifact_type_list._serialize_aws_json_1_1(
                value["artifact_types"]
            )
        )
    if "artifact_status" in value:
        import capo_ecr.types.artifact_status_filter

        out["artifactStatus"] = (
            capo_ecr.types.artifact_status_filter._serialize_aws_json_1_1(
                value["artifact_status"]
            )
        )
    return out

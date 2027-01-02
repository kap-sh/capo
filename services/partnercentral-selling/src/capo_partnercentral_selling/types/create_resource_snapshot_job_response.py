"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#CreateResourceSnapshotJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.resource_snapshot_job_arn
    import capo_partnercentral_selling.types.resource_snapshot_job_identifier


class CreateResourceSnapshotJobResponse(TypedDict, closed=True):
    id: NotRequired[
        "capo_partnercentral_selling.types.resource_snapshot_job_identifier.ResourceSnapshotJobIdentifier"
    ]
    """<p>The unique identifier for the created snapshot job.</p>"""
    arn: NotRequired[
        "capo_partnercentral_selling.types.resource_snapshot_job_arn.ResourceSnapshotJobArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the created snapshot job.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> CreateResourceSnapshotJobResponse:
    out: CreateResourceSnapshotJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    return out

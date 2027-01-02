"""Generated from Smithy shape ``com.amazonaws.iottwinmaker#GetMetadataTransferJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iottwinmaker.errors import DeserializationError

if TYPE_CHECKING:
    import capo_iottwinmaker.types.description
    import capo_iottwinmaker.types.destination_configuration
    import capo_iottwinmaker.types.id
    import capo_iottwinmaker.types.metadata_transfer_job_progress
    import capo_iottwinmaker.types.metadata_transfer_job_status
    import capo_iottwinmaker.types.role_arn
    import capo_iottwinmaker.types.source_configurations
    import capo_iottwinmaker.types.string
    import capo_iottwinmaker.types.timestamp
    import capo_iottwinmaker.types.twin_maker_arn


class GetMetadataTransferJobResponse(TypedDict, closed=True):
    metadata_transfer_job_id: "capo_iottwinmaker.types.id.Id"
    """<p>The metadata transfer job Id.</p>"""
    arn: "capo_iottwinmaker.types.twin_maker_arn.TwinMakerArn"
    """<p>The metadata transfer job ARN.</p>"""
    description: NotRequired["capo_iottwinmaker.types.description.Description"]
    """<p>The metadata transfer job description.</p>"""
    sources: "capo_iottwinmaker.types.source_configurations.SourceConfigurations"
    """<p>The metadata transfer job's sources.</p>"""
    destination: (
        "capo_iottwinmaker.types.destination_configuration.DestinationConfiguration"
    )
    """<p>The metadata transfer job's destination.</p>"""
    metadata_transfer_job_role: "capo_iottwinmaker.types.role_arn.RoleArn"
    """<p>The metadata transfer job's role.</p>"""
    report_url: NotRequired["capo_iottwinmaker.types.string.String"]
    """<p>The metadata transfer job's report URL.</p>"""
    creation_date_time: "capo_iottwinmaker.types.timestamp.Timestamp"
    """<p>The metadata transfer job's creation DateTime property.</p>"""
    update_date_time: "capo_iottwinmaker.types.timestamp.Timestamp"
    """<p>The metadata transfer job's update DateTime property.</p>"""
    status: (
        "capo_iottwinmaker.types.metadata_transfer_job_status.MetadataTransferJobStatus"
    )
    """<p>The metadata transfer job's status.</p>"""
    progress: NotRequired[
        "capo_iottwinmaker.types.metadata_transfer_job_progress.MetadataTransferJobProgress"
    ]
    """<p>The metadata transfer job's progress.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetMetadataTransferJobResponse:
    out: GetMetadataTransferJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("metadataTransferJobId") is not None:
        out["metadata_transfer_job_id"] = data["metadataTransferJobId"]
    else:
        out["metadata_transfer_job_id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("sources") is not None:
        import capo_iottwinmaker.types.source_configurations

        out["sources"] = (
            capo_iottwinmaker.types.source_configurations._deserialize_json(
                data["sources"]
            )
        )
    else:
        out["sources"] = []
    if data.get("destination") is not None:
        import capo_iottwinmaker.types.destination_configuration

        out["destination"] = (
            capo_iottwinmaker.types.destination_configuration._deserialize_json(
                data["destination"]
            )
        )
    else:
        raise DeserializationError(
            "GetMetadataTransferJobResponse.destination required"
        )
    if data.get("metadataTransferJobRole") is not None:
        out["metadata_transfer_job_role"] = data["metadataTransferJobRole"]
    else:
        out["metadata_transfer_job_role"] = ""
    if data.get("reportUrl") is not None:
        out["report_url"] = data["reportUrl"]
    if data.get("creationDateTime") is not None:
        import capo_iottwinmaker.types.timestamp

        out["creation_date_time"] = capo_iottwinmaker.types.timestamp._deserialize_json(
            data["creationDateTime"]
        )
    else:
        import datetime

        out["creation_date_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("updateDateTime") is not None:
        import capo_iottwinmaker.types.timestamp

        out["update_date_time"] = capo_iottwinmaker.types.timestamp._deserialize_json(
            data["updateDateTime"]
        )
    else:
        import datetime

        out["update_date_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("status") is not None:
        import capo_iottwinmaker.types.metadata_transfer_job_status

        out["status"] = (
            capo_iottwinmaker.types.metadata_transfer_job_status._deserialize_json(
                data["status"]
            )
        )
    else:
        raise DeserializationError("GetMetadataTransferJobResponse.status required")
    if data.get("progress") is not None:
        import capo_iottwinmaker.types.metadata_transfer_job_progress

        out["progress"] = (
            capo_iottwinmaker.types.metadata_transfer_job_progress._deserialize_json(
                data["progress"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.dataexchange#CreateJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dataexchange.types.arn
    import capo_dataexchange.types.asset_configuration
    import capo_dataexchange.types.id
    import capo_dataexchange.types.list_of_job_error
    import capo_dataexchange.types.response_details
    import capo_dataexchange.types.state
    import capo_dataexchange.types.timestamp
    import capo_dataexchange.types.type


class CreateJobResponse(TypedDict, closed=True):
    arn: NotRequired["capo_dataexchange.types.arn.Arn"]
    """<p>The ARN for the job.</p>"""
    asset_configuration: NotRequired[
        "capo_dataexchange.types.asset_configuration.AssetConfiguration"
    ]
    """<p>The configuration for the asset, including tags applied to assets created by the job.</p>"""
    created_at: NotRequired["capo_dataexchange.types.timestamp.Timestamp"]
    """<p>The date and time that the job was created, in ISO 8601 format.</p>"""
    details: NotRequired["capo_dataexchange.types.response_details.ResponseDetails"]
    """<p>Details about the job.</p>"""
    errors: NotRequired["capo_dataexchange.types.list_of_job_error.ListOfJobError"]
    """<p>The errors associated with jobs.</p>"""
    id: NotRequired["capo_dataexchange.types.id.Id"]
    """<p>The unique identifier for the job.</p>"""
    state: NotRequired["capo_dataexchange.types.state.State"]
    """<p>The state of the job.</p>"""
    type: NotRequired["capo_dataexchange.types.type.Type"]
    """<p>The job type.</p>"""
    updated_at: NotRequired["capo_dataexchange.types.timestamp.Timestamp"]
    """<p>The date and time that the job was last updated, in ISO 8601 format.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> CreateJobResponse:
    out: CreateJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("AssetConfiguration") is not None:
        import capo_dataexchange.types.asset_configuration

        out["asset_configuration"] = (
            capo_dataexchange.types.asset_configuration._deserialize_json(
                data["AssetConfiguration"]
            )
        )
    if data.get("CreatedAt") is not None:
        import capo_dataexchange.types.timestamp

        out["created_at"] = capo_dataexchange.types.timestamp._deserialize_json(
            data["CreatedAt"]
        )
    if data.get("Details") is not None:
        import capo_dataexchange.types.response_details

        out["details"] = capo_dataexchange.types.response_details._deserialize_json(
            data["Details"]
        )
    if data.get("Errors") is not None:
        import capo_dataexchange.types.list_of_job_error

        out["errors"] = capo_dataexchange.types.list_of_job_error._deserialize_json(
            data["Errors"]
        )
    if data.get("Id") is not None:
        out["id"] = data["Id"]
    if data.get("State") is not None:
        out["state"] = data["State"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("UpdatedAt") is not None:
        import capo_dataexchange.types.timestamp

        out["updated_at"] = capo_dataexchange.types.timestamp._deserialize_json(
            data["UpdatedAt"]
        )
    return out

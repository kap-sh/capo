"""Generated from Smithy shape ``com.amazonaws.finspace#GetKxChangesetResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.change_requests
    import capo_finspace.types.changeset_id
    import capo_finspace.types.changeset_status
    import capo_finspace.types.database_name
    import capo_finspace.types.environment_id
    import capo_finspace.types.error_info
    import capo_finspace.types.timestamp


class GetKxChangesetResponse(TypedDict, closed=True):
    changeset_id: NotRequired["capo_finspace.types.changeset_id.ChangesetId"]
    """<p>A unique identifier for the changeset.</p>"""
    database_name: NotRequired["capo_finspace.types.database_name.DatabaseName"]
    """<p>The name of the kdb database.</p>"""
    environment_id: NotRequired["capo_finspace.types.environment_id.EnvironmentId"]
    """<p>A unique identifier for the kdb environment.</p>"""
    change_requests: NotRequired["capo_finspace.types.change_requests.ChangeRequests"]
    """<p>A list of change request objects that are run in order.</p>"""
    created_timestamp: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p>The timestamp at which the changeset was created in FinSpace. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    active_from_timestamp: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p>Beginning time from which the changeset is active. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    last_modified_timestamp: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p>The timestamp at which the changeset was updated in FinSpace. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    status: NotRequired["capo_finspace.types.changeset_status.ChangesetStatus"]
    """<p>Status of the changeset creation process.</p> <ul> <li> <p>Pending – Changeset creation is pending.</p> </li> <li> <p>Processing – Changeset creation is running.</p> </li> <li> <p>Failed – Changeset creation has failed.</p> </li> <li> <p>Complete – Changeset creation has succeeded.</p> </li> </ul>"""
    error_info: NotRequired["capo_finspace.types.error_info.ErrorInfo"]
    """<p>Provides details in the event of a failed flow, including the error type and the related error message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetKxChangesetResponse:
    out: GetKxChangesetResponse = {}  # type: ignore[typeddict-item]
    if data.get("changesetId") is not None:
        out["changeset_id"] = data["changesetId"]
    if data.get("databaseName") is not None:
        out["database_name"] = data["databaseName"]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    if data.get("changeRequests") is not None:
        import capo_finspace.types.change_requests

        out["change_requests"] = capo_finspace.types.change_requests._deserialize_json(
            data["changeRequests"]
        )
    if data.get("createdTimestamp") is not None:
        import capo_finspace.types.timestamp

        out["created_timestamp"] = capo_finspace.types.timestamp._deserialize_json(
            data["createdTimestamp"]
        )
    if data.get("activeFromTimestamp") is not None:
        import capo_finspace.types.timestamp

        out["active_from_timestamp"] = capo_finspace.types.timestamp._deserialize_json(
            data["activeFromTimestamp"]
        )
    if data.get("lastModifiedTimestamp") is not None:
        import capo_finspace.types.timestamp

        out["last_modified_timestamp"] = (
            capo_finspace.types.timestamp._deserialize_json(
                data["lastModifiedTimestamp"]
            )
        )
    if data.get("status") is not None:
        import capo_finspace.types.changeset_status

        out["status"] = capo_finspace.types.changeset_status._deserialize_json(
            data["status"]
        )
    if data.get("errorInfo") is not None:
        import capo_finspace.types.error_info

        out["error_info"] = capo_finspace.types.error_info._deserialize_json(
            data["errorInfo"]
        )
    return out

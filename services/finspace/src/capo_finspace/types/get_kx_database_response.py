"""Generated from Smithy shape ``com.amazonaws.finspace#GetKxDatabaseResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.changeset_id
    import capo_finspace.types.database_arn
    import capo_finspace.types.database_name
    import capo_finspace.types.description
    import capo_finspace.types.environment_id
    import capo_finspace.types.num_bytes
    import capo_finspace.types.num_changesets
    import capo_finspace.types.num_files
    import capo_finspace.types.timestamp


class GetKxDatabaseResponse(TypedDict, closed=True):
    database_name: NotRequired["capo_finspace.types.database_name.DatabaseName"]
    """<p>The name of the kdb database for which the information is retrieved.</p>"""
    database_arn: NotRequired["capo_finspace.types.database_arn.DatabaseArn"]
    """<p>The ARN identifier of the database.</p>"""
    environment_id: NotRequired["capo_finspace.types.environment_id.EnvironmentId"]
    """<p>A unique identifier for the kdb environment.</p>"""
    description: NotRequired["capo_finspace.types.description.Description"]
    """<p>A description of the database.</p>"""
    created_timestamp: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p>The timestamp at which the database is created in FinSpace. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    last_modified_timestamp: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p>The last time that the database was modified. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    last_completed_changeset_id: NotRequired[
        "capo_finspace.types.changeset_id.ChangesetId"
    ]
    """<p>A unique identifier for the changeset.</p>"""
    num_bytes: "capo_finspace.types.num_bytes.numBytes"
    """<p>The total number of bytes in the database.</p>"""
    num_changesets: "capo_finspace.types.num_changesets.numChangesets"
    """<p>The total number of changesets in the database.</p>"""
    num_files: "capo_finspace.types.num_files.numFiles"
    """<p>The total number of files in the database.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> GetKxDatabaseResponse:
    out: GetKxDatabaseResponse = {}  # type: ignore[typeddict-item]
    if data.get("databaseName") is not None:
        out["database_name"] = data["databaseName"]
    if data.get("databaseArn") is not None:
        out["database_arn"] = data["databaseArn"]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    if data.get("description") is not None:
        out["description"] = data["description"]
    if data.get("createdTimestamp") is not None:
        import capo_finspace.types.timestamp

        out["created_timestamp"] = capo_finspace.types.timestamp._deserialize_json(
            data["createdTimestamp"]
        )
    if data.get("lastModifiedTimestamp") is not None:
        import capo_finspace.types.timestamp

        out["last_modified_timestamp"] = (
            capo_finspace.types.timestamp._deserialize_json(
                data["lastModifiedTimestamp"]
            )
        )
    if data.get("lastCompletedChangesetId") is not None:
        out["last_completed_changeset_id"] = data["lastCompletedChangesetId"]
    if data.get("numBytes") is not None:
        out["num_bytes"] = data["numBytes"]
    else:
        out["num_bytes"] = 0
    if data.get("numChangesets") is not None:
        out["num_changesets"] = data["numChangesets"]
    else:
        out["num_changesets"] = 0
    if data.get("numFiles") is not None:
        out["num_files"] = data["numFiles"]
    else:
        out["num_files"] = 0
    return out

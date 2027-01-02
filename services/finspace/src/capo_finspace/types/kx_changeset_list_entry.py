"""Generated from Smithy shape ``com.amazonaws.finspace#KxChangesetListEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_finspace.types.changeset_id
    import capo_finspace.types.changeset_status
    import capo_finspace.types.timestamp


class KxChangesetListEntry(TypedDict, closed=True):
    changeset_id: NotRequired["capo_finspace.types.changeset_id.ChangesetId"]
    """<p>A unique identifier for the changeset.</p>"""
    created_timestamp: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p>The timestamp at which the changeset was created in FinSpace. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    active_from_timestamp: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p>Beginning time from which the changeset is active. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    last_modified_timestamp: NotRequired["capo_finspace.types.timestamp.Timestamp"]
    """<p>The timestamp at which the changeset was modified. The value is determined as epoch time in milliseconds. For example, the value for Monday, November 1, 2021 12:00:00 PM UTC is specified as 1635768000000.</p>"""
    status: NotRequired["capo_finspace.types.changeset_status.ChangesetStatus"]
    """<p> Status of the changeset.</p> <ul> <li> <p>Pending – Changeset creation is pending.</p> </li> <li> <p>Processing – Changeset creation is running.</p> </li> <li> <p>Failed – Changeset creation has failed.</p> </li> <li> <p>Complete – Changeset creation has succeeded.</p> </li> </ul>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> KxChangesetListEntry:
    out: KxChangesetListEntry = {}  # type: ignore[typeddict-item]
    if data.get("changesetId") is not None:
        out["changeset_id"] = data["changesetId"]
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
    return out

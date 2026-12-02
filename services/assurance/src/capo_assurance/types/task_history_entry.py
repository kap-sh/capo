"""Generated from Smithy shape ``com.amazonaws.assurance#TaskHistoryEntry``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_assurance.types.task_history_comment


class TaskHistoryEntry(TypedDict, closed=True):
    comment: "capo_assurance.types.task_history_comment.TaskHistoryComment"
    """<p>The comment.</p>"""
    modified_by: "str"
    """<p>The identity of the principal who made this historical change.</p>"""
    updated_at: "datetime.datetime"
    """<p>The timestamp when this historical change was made.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: TaskHistoryEntry) -> dict:
    out: dict = {}
    out["comment"] = value["comment"]
    out["modifiedBy"] = value["modified_by"]
    import capo_assurance.types._prelude.timestamp

    out["updatedAt"] = capo_assurance.types._prelude.timestamp.serialize_cbor(
        value["updated_at"]
    )
    return out


def deserialize_cbor(data: dict) -> TaskHistoryEntry:
    out: TaskHistoryEntry = {}  # type: ignore[typeddict-item]
    if data.get("comment") is not None:
        out["comment"] = data["comment"]
    else:
        out["comment"] = ""
    if data.get("modifiedBy") is not None:
        out["modified_by"] = data["modifiedBy"]
    else:
        out["modified_by"] = ""
    if data.get("updatedAt") is not None:
        import capo_assurance.types._prelude.timestamp

        out["updated_at"] = capo_assurance.types._prelude.timestamp.deserialize_cbor(
            data["updatedAt"]
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out


def redact_sensitive(value: TaskHistoryEntry) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "comment" in value:
        out["comment"] = "*** Sensitive Data Redacted ***"
    return out

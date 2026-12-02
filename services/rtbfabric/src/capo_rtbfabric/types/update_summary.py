"""Generated from Smithy shape ``com.amazonaws.rtbfabric#UpdateSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_rtbfabric.types.update_id
    import capo_rtbfabric.types.update_status
    import capo_rtbfabric.types.update_type


class UpdateSummary(TypedDict, closed=True):
    update_id: "capo_rtbfabric.types.update_id.UpdateId"
    """<p>The unique identifier of the update.</p>"""
    type: "capo_rtbfabric.types.update_type.UpdateType"
    """<p>The type of change.</p>"""
    status: "capo_rtbfabric.types.update_status.UpdateStatus"
    """<p>The status of the update.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp of when the update was created.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: UpdateSummary) -> dict:
    out: dict = {}
    out["updateId"] = value["update_id"]
    import capo_rtbfabric.types.update_type

    out["type"] = capo_rtbfabric.types.update_type.serialize_json(value["type"])
    import capo_rtbfabric.types.update_status

    out["status"] = capo_rtbfabric.types.update_status.serialize_json(value["status"])
    import capo_rtbfabric.types._prelude.timestamp

    out["createdAt"] = capo_rtbfabric.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    return out


def deserialize_json(data: dict) -> UpdateSummary:
    out: UpdateSummary = {}  # type: ignore[typeddict-item]
    if data.get("updateId") is not None:
        out["update_id"] = data["updateId"]
    else:
        out["update_id"] = ""
    if data.get("type") is not None:
        import capo_rtbfabric.types.update_type

        out["type"] = capo_rtbfabric.types.update_type.deserialize_json(data["type"])
    else:
        import typing

        out["type"] = typing.cast("capo_rtbfabric.types.update_type.UpdateType", "")
    if data.get("status") is not None:
        import capo_rtbfabric.types.update_status

        out["status"] = capo_rtbfabric.types.update_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_rtbfabric.types.update_status.UpdateStatus", ""
        )
    if data.get("createdAt") is not None:
        import capo_rtbfabric.types._prelude.timestamp

        out["created_at"] = capo_rtbfabric.types._prelude.timestamp.deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out

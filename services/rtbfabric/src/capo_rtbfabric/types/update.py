"""Generated from Smithy shape ``com.amazonaws.rtbfabric#Update``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_rtbfabric.types.error_details
    import capo_rtbfabric.types.update_id
    import capo_rtbfabric.types.update_parameters
    import capo_rtbfabric.types.update_status
    import capo_rtbfabric.types.update_target
    import capo_rtbfabric.types.update_type


class Update(TypedDict, closed=True):
    update_id: "capo_rtbfabric.types.update_id.UpdateId"
    """<p>The unique identifier of the update.</p>"""
    type: "capo_rtbfabric.types.update_type.UpdateType"
    """<p>The type of change.</p>"""
    status: "capo_rtbfabric.types.update_status.UpdateStatus"
    """<p>The status of the update.</p>"""
    target: "capo_rtbfabric.types.update_target.UpdateTarget"
    """<p>The resource that the update targeted.</p>"""
    created_at: "datetime.datetime"
    """<p>The timestamp of when the update was created.</p>"""
    parameters: NotRequired["capo_rtbfabric.types.update_parameters.UpdateParameters"]
    """<p>The changes that the update requested.</p>"""
    error_details: NotRequired["capo_rtbfabric.types.error_details.ErrorDetails"]
    """<p>The causes of the failure. Present only when the update has failed.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: Update) -> dict:
    out: dict = {}
    out["updateId"] = value["update_id"]
    import capo_rtbfabric.types.update_type

    out["type"] = capo_rtbfabric.types.update_type.serialize_json(value["type"])
    import capo_rtbfabric.types.update_status

    out["status"] = capo_rtbfabric.types.update_status.serialize_json(value["status"])
    import capo_rtbfabric.types.update_target

    out["target"] = capo_rtbfabric.types.update_target.serialize_json(value["target"])
    import capo_rtbfabric.types._prelude.timestamp

    out["createdAt"] = capo_rtbfabric.types._prelude.timestamp.serialize_json(
        value["created_at"]
    )
    if "parameters" in value:
        import capo_rtbfabric.types.update_parameters

        out["parameters"] = capo_rtbfabric.types.update_parameters.serialize_json(
            value["parameters"]
        )
    if "error_details" in value:
        import capo_rtbfabric.types.error_details

        out["errorDetails"] = capo_rtbfabric.types.error_details.serialize_json(
            value["error_details"]
        )
    return out


def deserialize_json(data: dict) -> Update:
    out: Update = {}  # type: ignore[typeddict-item]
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
    if data.get("target") is not None:
        import capo_rtbfabric.types.update_target

        out["target"] = capo_rtbfabric.types.update_target.deserialize_json(
            data["target"]
        )
    else:
        out["target"] = {"$unknown": {"name": ""}}
    if data.get("createdAt") is not None:
        import capo_rtbfabric.types._prelude.timestamp

        out["created_at"] = capo_rtbfabric.types._prelude.timestamp.deserialize_json(
            data["createdAt"]
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("parameters") is not None:
        import capo_rtbfabric.types.update_parameters

        out["parameters"] = capo_rtbfabric.types.update_parameters.deserialize_json(
            data["parameters"]
        )
    if data.get("errorDetails") is not None:
        import capo_rtbfabric.types.error_details

        out["error_details"] = capo_rtbfabric.types.error_details.deserialize_json(
            data["errorDetails"]
        )
    return out


def redact_sensitive(value: Update) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "parameters" in value:
        import capo_rtbfabric.types.update_parameters

        out["parameters"] = capo_rtbfabric.types.update_parameters.redact_sensitive(
            value["parameters"]
        )
    return out

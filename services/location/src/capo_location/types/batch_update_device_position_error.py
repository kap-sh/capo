"""Generated from Smithy shape ``com.amazonaws.location#BatchUpdateDevicePositionError``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import TypedDict

from capo_location.errors import DeserializationError

if TYPE_CHECKING:
    import capo_location.types.batch_item_error
    import capo_location.types.id
    import capo_location.types.timestamp


class BatchUpdateDevicePositionError(TypedDict, closed=True):
    device_id: "capo_location.types.id.Id"
    """<p>The device associated with the failed location update.</p>"""
    sample_time: "capo_location.types.timestamp.Timestamp"
    """<p>The timestamp at which the device position was determined. Uses <a href="https://www.iso.org/iso-8601-date-and-time-format.html"> ISO 8601</a> format: <code>YYYY-MM-DDThh:mm:ss.sssZ</code>. </p>"""
    error: "capo_location.types.batch_item_error.BatchItemError"
    """<p>Contains details related to the error code such as the error code and error message.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchUpdateDevicePositionError:
    out: BatchUpdateDevicePositionError = {}  # type: ignore[typeddict-item]
    if data.get("DeviceId") is not None:
        out["device_id"] = data["DeviceId"]
    else:
        out["device_id"] = ""
    if data.get("SampleTime") is not None:
        import capo_location.types.timestamp

        out["sample_time"] = capo_location.types.timestamp._deserialize_json(
            data["SampleTime"]
        )
    else:
        import datetime

        out["sample_time"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("Error") is not None:
        import capo_location.types.batch_item_error

        out["error"] = capo_location.types.batch_item_error._deserialize_json(
            data["Error"]
        )
    else:
        raise DeserializationError("BatchUpdateDevicePositionError.error required")
    return out


def _redact_sensitive(value: BatchUpdateDevicePositionError) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sample_time" in value:
        out["sample_time"] = "*** Sensitive Data Redacted ***"
    return out

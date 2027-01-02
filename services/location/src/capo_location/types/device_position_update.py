"""Generated from Smithy shape ``com.amazonaws.location#DevicePositionUpdate``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_location.types.id
    import capo_location.types.position
    import capo_location.types.position_property_map
    import capo_location.types.positional_accuracy
    import capo_location.types.timestamp


class DevicePositionUpdate(TypedDict, closed=True):
    device_id: "capo_location.types.id.Id"
    """<p>The device associated to the position update.</p>"""
    sample_time: "capo_location.types.timestamp.Timestamp"
    """<p>The timestamp at which the device's position was determined. Uses <a href="https://www.iso.org/iso-8601-date-and-time-format.html">ISO 8601</a> format: <code>YYYY-MM-DDThh:mm:ss.sssZ</code> </p>"""
    position: "capo_location.types.position.Position"
    """<p>The latest device position defined in <a href="https://earth-info.nga.mil/index.php?dir=wgs84&amp;action=wgs84">WGS 84</a> format: <code>[X or longitude, Y or latitude]</code>.</p>"""
    accuracy: NotRequired["capo_location.types.positional_accuracy.PositionalAccuracy"]
    """<p>The accuracy of the device position.</p>"""
    position_properties: NotRequired[
        "capo_location.types.position_property_map.PositionPropertyMap"
    ]
    """<p>Associates one of more properties with the position update. A property is a key-value pair stored with the position update and added to any geofence event the update may trigger.</p> <p>Format: <code>"key" : "value"</code> </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DevicePositionUpdate) -> dict:
    out: dict = {}
    out["DeviceId"] = value["device_id"]
    import capo_location.types.timestamp

    out["SampleTime"] = capo_location.types.timestamp._serialize_json(
        value["sample_time"]
    )
    import capo_location.types.position

    out["Position"] = capo_location.types.position._serialize_json(value["position"])
    if "accuracy" in value:
        import capo_location.types.positional_accuracy

        out["Accuracy"] = capo_location.types.positional_accuracy._serialize_json(
            value["accuracy"]
        )
    if "position_properties" in value:
        import capo_location.types.position_property_map

        out["PositionProperties"] = (
            capo_location.types.position_property_map._serialize_json(
                value["position_properties"]
            )
        )
    return out


def _redact_sensitive(value: DevicePositionUpdate) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "sample_time" in value:
        out["sample_time"] = "*** Sensitive Data Redacted ***"
    if "position" in value:
        out["position"] = "*** Sensitive Data Redacted ***"
    if "accuracy" in value:
        import capo_location.types.positional_accuracy

        out["accuracy"] = capo_location.types.positional_accuracy._redact_sensitive(
            value["accuracy"]
        )
    if "position_properties" in value:
        out["position_properties"] = "*** Sensitive Data Redacted ***"
    return out

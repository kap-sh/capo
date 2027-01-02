"""Generated from Smithy shape ``com.amazonaws.location#DeviceState``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_location.types.cell_signals
    import capo_location.types.id
    import capo_location.types.position
    import capo_location.types.positional_accuracy
    import capo_location.types.timestamp
    import capo_location.types.wi_fi_access_point_list


class DeviceState(TypedDict, closed=True):
    device_id: "capo_location.types.id.Id"
    """<p>The device identifier.</p>"""
    sample_time: "capo_location.types.timestamp.Timestamp"
    """<p>The timestamp at which the device's position was determined. Uses <a href="https://www.iso.org/iso-8601-date-and-time-format.html"> ISO 8601 </a> format: <code>YYYY-MM-DDThh:mm:ss.sssZ</code>. </p>"""
    position: "capo_location.types.position.Position"
    """<p>The last known device position.</p>"""
    accuracy: NotRequired["capo_location.types.positional_accuracy.PositionalAccuracy"]
    ipv4_address: NotRequired["str"]
    """<p>The device's Ipv4 address.</p>"""
    wi_fi_access_points: NotRequired[
        "capo_location.types.wi_fi_access_point_list.WiFiAccessPointList"
    ]
    """<p>The Wi-Fi access points the device is using.</p>"""
    cell_signals: NotRequired["capo_location.types.cell_signals.CellSignals"]
    """<p>The cellular network infrastructure that the device is connected to.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DeviceState) -> dict:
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
    if "ipv4_address" in value:
        out["Ipv4Address"] = value["ipv4_address"]
    if "wi_fi_access_points" in value:
        import capo_location.types.wi_fi_access_point_list

        out["WiFiAccessPoints"] = (
            capo_location.types.wi_fi_access_point_list._serialize_json(
                value["wi_fi_access_points"]
            )
        )
    if "cell_signals" in value:
        import capo_location.types.cell_signals

        out["CellSignals"] = capo_location.types.cell_signals._serialize_json(
            value["cell_signals"]
        )
    return out


def _redact_sensitive(value: DeviceState) -> dict[str, Any]:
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
    return out

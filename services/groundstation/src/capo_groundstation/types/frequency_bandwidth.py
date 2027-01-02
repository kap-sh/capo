"""Generated from Smithy shape ``com.amazonaws.groundstation#FrequencyBandwidth``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.bandwidth_units


class FrequencyBandwidth(TypedDict, closed=True):
    value: "float"
    """<p>Specifies the signal bandwidth value. Valid values depend on the <code>Config</code> type and on the antenna capabilities at the ground station used for the contact. For the bandwidths supported at public ground stations, see the <a href="https://docs.aws.amazon.com/ground-station/latest/ug/locations.capabilities.html">AWS Ground Station Site Capabilities</a>. If you have access to a Dedicated Antenna, the Dedicated Antenna contract holder can provide this information.</p>"""
    units: "capo_groundstation.types.bandwidth_units.BandwidthUnits"
    """<p>Signal bandwidth units.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: FrequencyBandwidth) -> dict:
    out: dict = {}
    out["value"] = (
        "NaN"
        if value["value"] != value["value"]
        else "Infinity"
        if value["value"] == float("inf")
        else "-Infinity"
        if value["value"] == float("-inf")
        else value["value"]
    )
    import capo_groundstation.types.bandwidth_units

    out["units"] = capo_groundstation.types.bandwidth_units._serialize_json(
        value["units"]
    )
    return out


def _deserialize_json(data: dict) -> FrequencyBandwidth:
    out: FrequencyBandwidth = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = float(data["value"])
    else:
        out["value"] = 0.0
    if data.get("units") is not None:
        import capo_groundstation.types.bandwidth_units

        out["units"] = capo_groundstation.types.bandwidth_units._deserialize_json(
            data["units"]
        )
    else:
        import typing

        out["units"] = typing.cast(
            "capo_groundstation.types.bandwidth_units.BandwidthUnits", ""
        )
    return out

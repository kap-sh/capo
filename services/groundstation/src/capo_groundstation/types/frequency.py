"""Generated from Smithy shape ``com.amazonaws.groundstation#Frequency``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_groundstation.types.frequency_units


class Frequency(TypedDict, closed=True):
    value: "float"
    """<p>Specifies the frequency value. Valid values depend on the antenna capabilities at the ground station used for the contact. For the frequency ranges supported at public ground stations, see the <a href="https://docs.aws.amazon.com/ground-station/latest/ug/locations.capabilities.html">AWS Ground Station Site Capabilities</a>. If you have access to a Dedicated Antenna, the Dedicated Antenna contract holder can provide this information.</p>"""
    units: "capo_groundstation.types.frequency_units.FrequencyUnits"
    """<p>Frequency units.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: Frequency) -> dict:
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
    import capo_groundstation.types.frequency_units

    out["units"] = capo_groundstation.types.frequency_units._serialize_json(
        value["units"]
    )
    return out


def _deserialize_json(data: dict) -> Frequency:
    out: Frequency = {}  # type: ignore[typeddict-item]
    if data.get("value") is not None:
        out["value"] = float(data["value"])
    else:
        out["value"] = 0.0
    if data.get("units") is not None:
        import capo_groundstation.types.frequency_units

        out["units"] = capo_groundstation.types.frequency_units._deserialize_json(
            data["units"]
        )
    else:
        import typing

        out["units"] = typing.cast(
            "capo_groundstation.types.frequency_units.FrequencyUnits", ""
        )
    return out

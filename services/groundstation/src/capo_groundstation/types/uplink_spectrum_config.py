"""Generated from Smithy shape ``com.amazonaws.groundstation#UplinkSpectrumConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_groundstation.errors import DeserializationError

if TYPE_CHECKING:
    import capo_groundstation.types.frequency
    import capo_groundstation.types.frequency_bandwidth
    import capo_groundstation.types.polarization


class UplinkSpectrumConfig(TypedDict, closed=True):
    center_frequency: "capo_groundstation.types.frequency.Frequency"
    """<p>Specifies the center frequency of an uplink spectral <code>Config</code>. Valid values depend on the antenna capabilities at the ground station used for the contact. For the frequency ranges supported at public ground stations, see the <a href="https://docs.aws.amazon.com/ground-station/latest/ug/locations.capabilities.html">AWS Ground Station Site Capabilities</a>. If you have access to a Dedicated Antenna, the Dedicated Antenna contract holder can provide this information.</p>"""
    polarization: NotRequired["capo_groundstation.types.polarization.Polarization"]
    """<p>Polarization of an uplink spectral <code>Config</code>. Capturing both <code>"RIGHT_HAND"</code> and <code>"LEFT_HAND"</code> polarization requires two separate configs.</p>"""
    bandwidth: NotRequired[
        "capo_groundstation.types.frequency_bandwidth.FrequencyBandwidth"
    ]
    """<p>Specifies the signal bandwidth of an uplink spectral <code>Config</code>. Valid values depend on the antenna capabilities at the ground station used for the contact. For the bandwidths supported at public ground stations, see the <a href="https://docs.aws.amazon.com/ground-station/latest/ug/locations.capabilities.html">AWS Ground Station Site Capabilities</a>. If you have access to a Dedicated Antenna, the Dedicated Antenna contract holder can provide this information.</p> <p>If you don't provide a value, AWS Ground Station uses an effective bandwidth of 15 MHz for provisioning.</p> <p>Provide the <code>bandwidth</code> field so that AWS Ground Station validates your request against the antenna capabilities at scheduling time. If the bandwidth isn't supported at the selected ground station, the contact ends in <code>FAILED_TO_SCHEDULE</code> status. This lets you correct the configuration before the contact runs. The service can also use this value to configure the data streams, which further reduces the likelihood of data loss.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UplinkSpectrumConfig) -> dict:
    out: dict = {}
    import capo_groundstation.types.frequency

    out["centerFrequency"] = capo_groundstation.types.frequency._serialize_json(
        value["center_frequency"]
    )
    if "polarization" in value:
        import capo_groundstation.types.polarization

        out["polarization"] = capo_groundstation.types.polarization._serialize_json(
            value["polarization"]
        )
    if "bandwidth" in value:
        import capo_groundstation.types.frequency_bandwidth

        out["bandwidth"] = capo_groundstation.types.frequency_bandwidth._serialize_json(
            value["bandwidth"]
        )
    return out


def _deserialize_json(data: dict) -> UplinkSpectrumConfig:
    out: UplinkSpectrumConfig = {}  # type: ignore[typeddict-item]
    if data.get("centerFrequency") is not None:
        import capo_groundstation.types.frequency

        out["center_frequency"] = capo_groundstation.types.frequency._deserialize_json(
            data["centerFrequency"]
        )
    else:
        raise DeserializationError("UplinkSpectrumConfig.center_frequency required")
    if data.get("polarization") is not None:
        import capo_groundstation.types.polarization

        out["polarization"] = capo_groundstation.types.polarization._deserialize_json(
            data["polarization"]
        )
    if data.get("bandwidth") is not None:
        import capo_groundstation.types.frequency_bandwidth

        out["bandwidth"] = (
            capo_groundstation.types.frequency_bandwidth._deserialize_json(
                data["bandwidth"]
            )
        )
    return out

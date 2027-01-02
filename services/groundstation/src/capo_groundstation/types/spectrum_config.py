"""Generated from Smithy shape ``com.amazonaws.groundstation#SpectrumConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_groundstation.errors import DeserializationError

if TYPE_CHECKING:
    import capo_groundstation.types.frequency
    import capo_groundstation.types.frequency_bandwidth
    import capo_groundstation.types.polarization


class SpectrumConfig(TypedDict, closed=True):
    center_frequency: "capo_groundstation.types.frequency.Frequency"
    """<p>Specifies the center frequency of a spectral <code>Config</code>. Valid values depend on the antenna capabilities at the ground station used for the contact. For the frequency ranges supported at public ground stations, see the <a href="https://docs.aws.amazon.com/ground-station/latest/ug/locations.capabilities.html">AWS Ground Station Site Capabilities</a>. If you have access to a Dedicated Antenna, the Dedicated Antenna contract holder can provide this information.</p>"""
    bandwidth: "capo_groundstation.types.frequency_bandwidth.FrequencyBandwidth"
    """<p>Specifies the signal bandwidth of a spectral <code>Config</code>. Valid values depend on the <code>Config</code> type and on the antenna capabilities at the ground station used for the contact. For the bandwidths supported at public ground stations, see the <a href="https://docs.aws.amazon.com/ground-station/latest/ug/locations.capabilities.html">AWS Ground Station Site Capabilities</a>. If you have access to a Dedicated Antenna, the Dedicated Antenna contract holder can provide this information.</p> <p>For the uplink bandwidth, use the <code>bandwidth</code> field of <code>UplinkSpectrumConfig</code>.</p>"""
    polarization: NotRequired["capo_groundstation.types.polarization.Polarization"]
    """<p>Polarization of a spectral <code>Config</code>. Capturing both <code>"RIGHT_HAND"</code> and <code>"LEFT_HAND"</code> polarization requires two separate configs.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SpectrumConfig) -> dict:
    out: dict = {}
    import capo_groundstation.types.frequency

    out["centerFrequency"] = capo_groundstation.types.frequency._serialize_json(
        value["center_frequency"]
    )
    import capo_groundstation.types.frequency_bandwidth

    out["bandwidth"] = capo_groundstation.types.frequency_bandwidth._serialize_json(
        value["bandwidth"]
    )
    if "polarization" in value:
        import capo_groundstation.types.polarization

        out["polarization"] = capo_groundstation.types.polarization._serialize_json(
            value["polarization"]
        )
    return out


def _deserialize_json(data: dict) -> SpectrumConfig:
    out: SpectrumConfig = {}  # type: ignore[typeddict-item]
    if data.get("centerFrequency") is not None:
        import capo_groundstation.types.frequency

        out["center_frequency"] = capo_groundstation.types.frequency._deserialize_json(
            data["centerFrequency"]
        )
    else:
        raise DeserializationError("SpectrumConfig.center_frequency required")
    if data.get("bandwidth") is not None:
        import capo_groundstation.types.frequency_bandwidth

        out["bandwidth"] = (
            capo_groundstation.types.frequency_bandwidth._deserialize_json(
                data["bandwidth"]
            )
        )
    else:
        raise DeserializationError("SpectrumConfig.bandwidth required")
    if data.get("polarization") is not None:
        import capo_groundstation.types.polarization

        out["polarization"] = capo_groundstation.types.polarization._deserialize_json(
            data["polarization"]
        )
    return out

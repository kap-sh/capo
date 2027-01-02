"""Generated from Smithy shape ``com.amazonaws.mediaconnect#EncodingParameters``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mediaconnect.types.encoder_profile


class EncodingParameters(TypedDict, closed=True):
    compression_factor: NotRequired["float"]
    """<p> A value that is used to calculate compression for an output. The bitrate of the output is calculated as follows: Output bitrate = (1 / compressionFactor) * (source bitrate) This property only applies to outputs that use the ST 2110 JPEG XS protocol, with a flow source that uses the CDI protocol. Valid values are floating point numbers in the range of 3.0 to 10.0, inclusive.</p>"""
    encoder_profile: NotRequired[
        "capo_mediaconnect.types.encoder_profile.EncoderProfile"
    ]
    """<p> A setting on the encoder that drives compression settings. This property only applies to video media streams associated with outputs that use the ST 2110 JPEG XS protocol, with a flow source that uses the CDI protocol.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> EncodingParameters:
    out: EncodingParameters = {}  # type: ignore[typeddict-item]
    if data.get("compressionFactor") is not None:
        out["compression_factor"] = float(data["compressionFactor"])
    if data.get("encoderProfile") is not None:
        import capo_mediaconnect.types.encoder_profile

        out["encoder_profile"] = (
            capo_mediaconnect.types.encoder_profile._deserialize_json(
                data["encoderProfile"]
            )
        )
    return out

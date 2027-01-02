"""Generated from Smithy shape ``com.amazonaws.groundstation#ConfigDetails``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_groundstation.errors import DeserializationError
from capo_groundstation.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_groundstation.types.antenna_demod_decode_details
    import capo_groundstation.types.endpoint_details
    import capo_groundstation.types.s3_recording_details


class ConfigDetailsEndpointDetailsMember(TypedDict, closed=True):
    endpointDetails: "capo_groundstation.types.endpoint_details.EndpointDetails"


class ConfigDetailsAntennaDemodDecodeDetailsMember(TypedDict, closed=True):
    antennaDemodDecodeDetails: "capo_groundstation.types.antenna_demod_decode_details.AntennaDemodDecodeDetails"


class ConfigDetailsS3RecordingDetailsMember(TypedDict, closed=True):
    s3RecordingDetails: (
        "capo_groundstation.types.s3_recording_details.S3RecordingDetails"
    )


ConfigDetails: TypeAlias = (
    ConfigDetailsEndpointDetailsMember
    | ConfigDetailsAntennaDemodDecodeDetailsMember
    | ConfigDetailsS3RecordingDetailsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ConfigDetails:
    if data.get("endpointDetails") is not None:
        import capo_groundstation.types.endpoint_details

        return {
            "endpointDetails": capo_groundstation.types.endpoint_details._deserialize_json(
                data["endpointDetails"]
            )
        }
    elif data.get("antennaDemodDecodeDetails") is not None:
        import capo_groundstation.types.antenna_demod_decode_details

        return {
            "antennaDemodDecodeDetails": capo_groundstation.types.antenna_demod_decode_details._deserialize_json(
                data["antennaDemodDecodeDetails"]
            )
        }
    elif data.get("s3RecordingDetails") is not None:
        import capo_groundstation.types.s3_recording_details

        return {
            "s3RecordingDetails": capo_groundstation.types.s3_recording_details._deserialize_json(
                data["s3RecordingDetails"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ConfigDetails: no recognized variant key")

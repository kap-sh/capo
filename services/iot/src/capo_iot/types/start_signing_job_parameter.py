"""Generated from Smithy shape ``com.amazonaws.iot#StartSigningJobParameter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.destination
    import capo_iot.types.signing_profile_name
    import capo_iot.types.signing_profile_parameter


class StartSigningJobParameter(TypedDict, closed=True):
    signing_profile_parameter: NotRequired[
        "capo_iot.types.signing_profile_parameter.SigningProfileParameter"
    ]
    """<p>Describes the code-signing profile.</p>"""
    signing_profile_name: NotRequired[
        "capo_iot.types.signing_profile_name.SigningProfileName"
    ]
    """<p>The code-signing profile name.</p>"""
    destination: NotRequired["capo_iot.types.destination.Destination"]
    """<p>The location to write the code-signed file.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: StartSigningJobParameter) -> dict:
    out: dict = {}
    if "signing_profile_parameter" in value:
        import capo_iot.types.signing_profile_parameter

        out["signingProfileParameter"] = (
            capo_iot.types.signing_profile_parameter._serialize_json(
                value["signing_profile_parameter"]
            )
        )
    if "signing_profile_name" in value:
        out["signingProfileName"] = value["signing_profile_name"]
    if "destination" in value:
        import capo_iot.types.destination

        out["destination"] = capo_iot.types.destination._serialize_json(
            value["destination"]
        )
    return out


def _deserialize_json(data: dict) -> StartSigningJobParameter:
    out: StartSigningJobParameter = {}  # type: ignore[typeddict-item]
    if data.get("signingProfileParameter") is not None:
        import capo_iot.types.signing_profile_parameter

        out["signing_profile_parameter"] = (
            capo_iot.types.signing_profile_parameter._deserialize_json(
                data["signingProfileParameter"]
            )
        )
    if data.get("signingProfileName") is not None:
        out["signing_profile_name"] = data["signingProfileName"]
    if data.get("destination") is not None:
        import capo_iot.types.destination

        out["destination"] = capo_iot.types.destination._deserialize_json(
            data["destination"]
        )
    return out

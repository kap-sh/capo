"""Generated from Smithy shape ``com.amazonaws.medialive#NetworkInputSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.hls_input_settings
    import capo_medialive.types.multicast_input_settings
    import capo_medialive.types.network_input_server_validation


class NetworkInputSettings(TypedDict, closed=True):
    hls_input_settings: NotRequired[
        "capo_medialive.types.hls_input_settings.HlsInputSettings"
    ]
    """Specifies HLS input settings when the uri is for a HLS manifest."""
    server_validation: NotRequired[
        "capo_medialive.types.network_input_server_validation.NetworkInputServerValidation"
    ]
    """Check HTTPS server certificates. When set to checkCryptographyOnly, cryptography in the certificate will be checked, but not the server's name. Certain subdomains (notably S3 buckets that use dots in the bucket name) do not strictly match the corresponding certificate's wildcard pattern and would otherwise cause the event to error. This setting is ignored for protocols that do not use https."""
    multicast_input_settings: NotRequired[
        "capo_medialive.types.multicast_input_settings.MulticastInputSettings"
    ]
    """Specifies multicast input settings when the uri is for a multicast event."""


# --- restJson1 ser/de ---
def _serialize_json(value: NetworkInputSettings) -> dict:
    out: dict = {}
    if "hls_input_settings" in value:
        import capo_medialive.types.hls_input_settings

        out["hlsInputSettings"] = (
            capo_medialive.types.hls_input_settings._serialize_json(
                value["hls_input_settings"]
            )
        )
    if "server_validation" in value:
        import capo_medialive.types.network_input_server_validation

        out["serverValidation"] = (
            capo_medialive.types.network_input_server_validation._serialize_json(
                value["server_validation"]
            )
        )
    if "multicast_input_settings" in value:
        import capo_medialive.types.multicast_input_settings

        out["multicastInputSettings"] = (
            capo_medialive.types.multicast_input_settings._serialize_json(
                value["multicast_input_settings"]
            )
        )
    return out


def _deserialize_json(data: dict) -> NetworkInputSettings:
    out: NetworkInputSettings = {}  # type: ignore[typeddict-item]
    if data.get("hlsInputSettings") is not None:
        import capo_medialive.types.hls_input_settings

        out["hls_input_settings"] = (
            capo_medialive.types.hls_input_settings._deserialize_json(
                data["hlsInputSettings"]
            )
        )
    if data.get("serverValidation") is not None:
        import capo_medialive.types.network_input_server_validation

        out["server_validation"] = (
            capo_medialive.types.network_input_server_validation._deserialize_json(
                data["serverValidation"]
            )
        )
    if data.get("multicastInputSettings") is not None:
        import capo_medialive.types.multicast_input_settings

        out["multicast_input_settings"] = (
            capo_medialive.types.multicast_input_settings._deserialize_json(
                data["multicastInputSettings"]
            )
        )
    return out

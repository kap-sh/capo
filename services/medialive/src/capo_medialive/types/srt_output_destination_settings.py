"""Generated from Smithy shape ``com.amazonaws.medialive#SrtOutputDestinationSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__integer_min1_max65535
    import capo_medialive.types.__string
    import capo_medialive.types.connection_mode


class SrtOutputDestinationSettings(TypedDict, closed=True):
    encryption_passphrase_secret_arn: NotRequired[
        "capo_medialive.types.__string.__string"
    ]
    """Arn used to extract the password from Secrets Manager"""
    stream_id: NotRequired["capo_medialive.types.__string.__string"]
    """Stream id for SRT destinations (URLs of type srt://)"""
    url: NotRequired["capo_medialive.types.__string.__string"]
    """A URL specifying a destination"""
    connection_mode: NotRequired["capo_medialive.types.connection_mode.ConnectionMode"]
    """Specifies the mode the output should use for connection establishment. CALLER mode requires URL, LISTENER mode requires port."""
    listener_port: NotRequired[
        "capo_medialive.types.__integer_min1_max65535.__integerMin1Max65535"
    ]
    """Port number for listener mode connections (required when connectionMode is LISTENER, must not be provided when connectionMode is CALLER)."""


# --- restJson1 ser/de ---
def _serialize_json(value: SrtOutputDestinationSettings) -> dict:
    out: dict = {}
    if "encryption_passphrase_secret_arn" in value:
        out["encryptionPassphraseSecretArn"] = value["encryption_passphrase_secret_arn"]
    if "stream_id" in value:
        out["streamId"] = value["stream_id"]
    if "url" in value:
        out["url"] = value["url"]
    if "connection_mode" in value:
        import capo_medialive.types.connection_mode

        out["connectionMode"] = capo_medialive.types.connection_mode._serialize_json(
            value["connection_mode"]
        )
    if "listener_port" in value:
        out["listenerPort"] = value["listener_port"]
    return out


def _deserialize_json(data: dict) -> SrtOutputDestinationSettings:
    out: SrtOutputDestinationSettings = {}  # type: ignore[typeddict-item]
    if data.get("encryptionPassphraseSecretArn") is not None:
        out["encryption_passphrase_secret_arn"] = data["encryptionPassphraseSecretArn"]
    if data.get("streamId") is not None:
        out["stream_id"] = data["streamId"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    if data.get("connectionMode") is not None:
        import capo_medialive.types.connection_mode

        out["connection_mode"] = capo_medialive.types.connection_mode._deserialize_json(
            data["connectionMode"]
        )
    if data.get("listenerPort") is not None:
        out["listener_port"] = data["listenerPort"]
    return out

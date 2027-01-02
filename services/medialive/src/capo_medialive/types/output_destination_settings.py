"""Generated from Smithy shape ``com.amazonaws.medialive#OutputDestinationSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class OutputDestinationSettings(TypedDict, closed=True):
    password_param: NotRequired["capo_medialive.types.__string.__string"]
    """key used to extract the password from EC2 Parameter store"""
    stream_name: NotRequired["capo_medialive.types.__string.__string"]
    """Stream name for RTMP destinations (URLs of type rtmp://)"""
    url: NotRequired["capo_medialive.types.__string.__string"]
    """A URL specifying a destination"""
    username: NotRequired["capo_medialive.types.__string.__string"]
    """username for destination"""
    virtual_source_address: NotRequired["capo_medialive.types.__string.__string"]
    """Specifies the source IP address for outbound multicast packets."""


# --- restJson1 ser/de ---
def _serialize_json(value: OutputDestinationSettings) -> dict:
    out: dict = {}
    if "password_param" in value:
        out["passwordParam"] = value["password_param"]
    if "stream_name" in value:
        out["streamName"] = value["stream_name"]
    if "url" in value:
        out["url"] = value["url"]
    if "username" in value:
        out["username"] = value["username"]
    if "virtual_source_address" in value:
        out["virtualSourceAddress"] = value["virtual_source_address"]
    return out


def _deserialize_json(data: dict) -> OutputDestinationSettings:
    out: OutputDestinationSettings = {}  # type: ignore[typeddict-item]
    if data.get("passwordParam") is not None:
        out["password_param"] = data["passwordParam"]
    if data.get("streamName") is not None:
        out["stream_name"] = data["streamName"]
    if data.get("url") is not None:
        out["url"] = data["url"]
    if data.get("username") is not None:
        out["username"] = data["username"]
    if data.get("virtualSourceAddress") is not None:
        out["virtual_source_address"] = data["virtualSourceAddress"]
    return out

"""Generated from Smithy shape ``com.amazonaws.medialive#InputDeviceMediaConnectSettings``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_medialive.types.__string


class InputDeviceMediaConnectSettings(TypedDict, closed=True):
    flow_arn: NotRequired["capo_medialive.types.__string.__string"]
    """The ARN of the MediaConnect flow."""
    role_arn: NotRequired["capo_medialive.types.__string.__string"]
    """The ARN for the role that MediaLive assumes to access the attached flow and secret."""
    secret_arn: NotRequired["capo_medialive.types.__string.__string"]
    """The ARN of the secret used to encrypt the stream."""
    source_name: NotRequired["capo_medialive.types.__string.__string"]
    """The name of the MediaConnect flow source."""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> InputDeviceMediaConnectSettings:
    out: InputDeviceMediaConnectSettings = {}  # type: ignore[typeddict-item]
    if data.get("flowArn") is not None:
        out["flow_arn"] = data["flowArn"]
    if data.get("roleArn") is not None:
        out["role_arn"] = data["roleArn"]
    if data.get("secretArn") is not None:
        out["secret_arn"] = data["secretArn"]
    if data.get("sourceName") is not None:
        out["source_name"] = data["sourceName"]
    return out

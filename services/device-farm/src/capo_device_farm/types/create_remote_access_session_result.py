"""Generated from Smithy shape ``com.amazonaws.devicefarm#CreateRemoteAccessSessionResult``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.remote_access_session


class CreateRemoteAccessSessionResult(TypedDict, closed=True):
    remote_access_session: NotRequired[
        "capo_device_farm.types.remote_access_session.RemoteAccessSession"
    ]
    """<p>A container that describes the remote access session when the request to create a remote access session is sent.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CreateRemoteAccessSessionResult:
    out: CreateRemoteAccessSessionResult = {}  # type: ignore[typeddict-item]
    if data.get("remoteAccessSession") is not None:
        import capo_device_farm.types.remote_access_session

        out["remote_access_session"] = (
            capo_device_farm.types.remote_access_session._deserialize_aws_json_1_1(
                data["remoteAccessSession"]
            )
        )
    return out


def _redact_sensitive(value: CreateRemoteAccessSessionResult) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "remote_access_session" in value:
        import capo_device_farm.types.remote_access_session

        out["remote_access_session"] = (
            capo_device_farm.types.remote_access_session._redact_sensitive(
                value["remote_access_session"]
            )
        )
    return out

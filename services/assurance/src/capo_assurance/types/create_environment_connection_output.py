"""Generated from Smithy shape ``com.amazonaws.assurance#CreateEnvironmentConnectionOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.authorization_url
    import capo_assurance.types.connection_status


class CreateEnvironmentConnectionOutput(TypedDict, closed=True):
    status: "capo_assurance.types.connection_status.ConnectionStatus"
    """<p>The status of the connection. To get the other attributes of the connection, call <code>ListEnvironmentConnections</code>.</p>"""
    authorization_url: NotRequired[
        "capo_assurance.types.authorization_url.AuthorizationUrl"
    ]
    """<p>The URL to open in a browser to approve access at GitHub or Microsoft. The response includes this URL only for a <code>github</code> or <code>sharepoint</code> connection with a status of <code>PENDING</code>. The connection becomes <code>ACTIVE</code> after you approve access.</p> <p>The response includes this URL only once. If you lose it, call <code>CreateEnvironmentConnection</code> again.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: CreateEnvironmentConnectionOutput) -> dict:
    out: dict = {}
    import capo_assurance.types.connection_status

    out["status"] = capo_assurance.types.connection_status.serialize_cbor(
        value["status"]
    )
    if "authorization_url" in value:
        out["authorizationUrl"] = value["authorization_url"]
    return out


def deserialize_cbor(data: dict) -> CreateEnvironmentConnectionOutput:
    out: CreateEnvironmentConnectionOutput = {}  # type: ignore[typeddict-item]
    if data.get("status") is not None:
        import capo_assurance.types.connection_status

        out["status"] = capo_assurance.types.connection_status.deserialize_cbor(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_assurance.types.connection_status.ConnectionStatus", ""
        )
    if data.get("authorizationUrl") is not None:
        out["authorization_url"] = data["authorizationUrl"]
    return out


def redact_sensitive(value: CreateEnvironmentConnectionOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "authorization_url" in value:
        out["authorization_url"] = "*** Sensitive Data Redacted ***"
    return out

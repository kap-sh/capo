"""Generated from Smithy shape ``com.amazonaws.odb#DatabaseConnectionStringProfile``."""

from typing_extensions import NotRequired, TypedDict


class DatabaseConnectionStringProfile(TypedDict, closed=True):
    consumer_group: NotRequired["str"]
    """<p>The consumer group associated with the connection string profile.</p>"""
    display_name: NotRequired["str"]
    """<p>The user-friendly name of the connection string profile.</p>"""
    host_format: NotRequired["str"]
    """<p>The host name format used in the connection string.</p>"""
    is_regional: NotRequired["bool"]
    """<p>Indicates whether the connection string profile is regional.</p>"""
    protocol: NotRequired["str"]
    """<p>The protocol used by the connection string profile.</p>"""
    session_mode: NotRequired["str"]
    """<p>The session mode of the connection string profile.</p>"""
    syntax_format: NotRequired["str"]
    """<p>The syntax format of the connection string profile.</p>"""
    tls_authentication: NotRequired["str"]
    """<p>The TLS authentication method used by the connection string profile.</p>"""
    value: NotRequired["str"]
    """<p>The connection string value of the profile.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> DatabaseConnectionStringProfile:
    out: DatabaseConnectionStringProfile = {}  # type: ignore[typeddict-item]
    if data.get("consumerGroup") is not None:
        out["consumer_group"] = data["consumerGroup"]
    if data.get("displayName") is not None:
        out["display_name"] = data["displayName"]
    if data.get("hostFormat") is not None:
        out["host_format"] = data["hostFormat"]
    if data.get("isRegional") is not None:
        out["is_regional"] = data["isRegional"]
    if data.get("protocol") is not None:
        out["protocol"] = data["protocol"]
    if data.get("sessionMode") is not None:
        out["session_mode"] = data["sessionMode"]
    if data.get("syntaxFormat") is not None:
        out["syntax_format"] = data["syntaxFormat"]
    if data.get("tlsAuthentication") is not None:
        out["tls_authentication"] = data["tlsAuthentication"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out

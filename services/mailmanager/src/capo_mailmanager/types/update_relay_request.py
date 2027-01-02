"""Generated from Smithy shape ``com.amazonaws.mailmanager#UpdateRelayRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_mailmanager.types.relay_authentication
    import capo_mailmanager.types.relay_id
    import capo_mailmanager.types.relay_name
    import capo_mailmanager.types.relay_server_name
    import capo_mailmanager.types.relay_server_port


class UpdateRelayRequest(TypedDict, closed=True):
    relay_id: "capo_mailmanager.types.relay_id.RelayId"
    """<p>The unique relay identifier.</p>"""
    relay_name: NotRequired["capo_mailmanager.types.relay_name.RelayName"]
    """<p>The name of the relay resource.</p>"""
    server_name: NotRequired["capo_mailmanager.types.relay_server_name.RelayServerName"]
    """<p>The destination relay server address.</p>"""
    server_port: NotRequired["capo_mailmanager.types.relay_server_port.RelayServerPort"]
    """<p>The destination relay server port.</p>"""
    authentication: NotRequired[
        "capo_mailmanager.types.relay_authentication.RelayAuthentication"
    ]
    """<p>Authentication for the relay destination server—specify the secretARN where the SMTP credentials are stored.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateRelayRequest) -> dict:
    out: dict = {}
    out["RelayId"] = value["relay_id"]
    if "relay_name" in value:
        out["RelayName"] = value["relay_name"]
    if "server_name" in value:
        out["ServerName"] = value["server_name"]
    if "server_port" in value:
        out["ServerPort"] = value["server_port"]
    if "authentication" in value:
        import capo_mailmanager.types.relay_authentication

        out["Authentication"] = (
            capo_mailmanager.types.relay_authentication._serialize_aws_json_1_0(
                value["authentication"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateRelayRequest) -> dict:
    out: dict = {}
    out["RelayId"] = value["relay_id"]
    if "relay_name" in value:
        out["RelayName"] = value["relay_name"]
    if "server_name" in value:
        out["ServerName"] = value["server_name"]
    if "server_port" in value:
        out["ServerPort"] = value["server_port"]
    if "authentication" in value:
        import capo_mailmanager.types.relay_authentication

        out["Authentication"] = (
            capo_mailmanager.types.relay_authentication._serialize_cbor(
                value["authentication"]
            )
        )
    return out

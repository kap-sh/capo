"""Generated from Smithy shape ``com.amazonaws.workspacesweb#Session``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_web.types.arn
    import capo_workspaces_web.types.ip_address_list
    import capo_workspaces_web.types.session_status
    import capo_workspaces_web.types.string_type
    import capo_workspaces_web.types.timestamp
    import capo_workspaces_web.types.username


class Session(TypedDict, closed=True):
    portal_arn: NotRequired["capo_workspaces_web.types.arn.ARN"]
    """<p>The ARN of the web portal.</p>"""
    session_id: NotRequired["capo_workspaces_web.types.string_type.StringType"]
    """<p>The ID of the session.</p>"""
    username: NotRequired["capo_workspaces_web.types.username.Username"]
    """<p>The username of the session.</p>"""
    client_ip_addresses: NotRequired[
        "capo_workspaces_web.types.ip_address_list.IpAddressList"
    ]
    """<p>The IP address of the client.</p>"""
    status: NotRequired["capo_workspaces_web.types.session_status.SessionStatus"]
    """<p>The status of the session.</p>"""
    start_time: NotRequired["capo_workspaces_web.types.timestamp.Timestamp"]
    """<p>The start time of the session.</p>"""
    end_time: NotRequired["capo_workspaces_web.types.timestamp.Timestamp"]
    """<p>The end time of the session.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> Session:
    out: Session = {}  # type: ignore[typeddict-item]
    if data.get("portalArn") is not None:
        out["portal_arn"] = data["portalArn"]
    if data.get("sessionId") is not None:
        out["session_id"] = data["sessionId"]
    if data.get("username") is not None:
        out["username"] = data["username"]
    if data.get("clientIpAddresses") is not None:
        import capo_workspaces_web.types.ip_address_list

        out["client_ip_addresses"] = (
            capo_workspaces_web.types.ip_address_list._deserialize_json(
                data["clientIpAddresses"]
            )
        )
    if data.get("status") is not None:
        import capo_workspaces_web.types.session_status

        out["status"] = capo_workspaces_web.types.session_status._deserialize_json(
            data["status"]
        )
    if data.get("startTime") is not None:
        import capo_workspaces_web.types.timestamp

        out["start_time"] = capo_workspaces_web.types.timestamp._deserialize_json(
            data["startTime"]
        )
    if data.get("endTime") is not None:
        import capo_workspaces_web.types.timestamp

        out["end_time"] = capo_workspaces_web.types.timestamp._deserialize_json(
            data["endTime"]
        )
    return out


def _redact_sensitive(value: Session) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "username" in value:
        out["username"] = "*** Sensitive Data Redacted ***"
    if "client_ip_addresses" in value:
        import capo_workspaces_web.types.ip_address_list

        out["client_ip_addresses"] = (
            capo_workspaces_web.types.ip_address_list._redact_sensitive(
                value["client_ip_addresses"]
            )
        )
    return out

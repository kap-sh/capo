"""Generated from Smithy shape ``com.amazonaws.databasemigrationservice#ServerShortInfoResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_database_migration_service.types.string


class ServerShortInfoResponse(TypedDict, closed=True):
    server_id: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The ID of a server in a Fleet Advisor collector inventory.</p>"""
    ip_address: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The IP address of a server in a Fleet Advisor collector inventory.</p>"""
    server_name: NotRequired["capo_database_migration_service.types.string.String"]
    """<p>The name address of a server in a Fleet Advisor collector inventory.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ServerShortInfoResponse:
    out: ServerShortInfoResponse = {}  # type: ignore[typeddict-item]
    if data.get("ServerId") is not None:
        out["server_id"] = data["ServerId"]
    if data.get("IpAddress") is not None:
        out["ip_address"] = data["IpAddress"]
    if data.get("ServerName") is not None:
        out["server_name"] = data["ServerName"]
    return out

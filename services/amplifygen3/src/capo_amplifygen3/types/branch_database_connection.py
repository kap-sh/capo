"""Generated from Smithy shape ``com.amazonaws.amplifygen3#BranchDatabaseConnection``."""

from typing_extensions import TypedDict


class BranchDatabaseConnection(TypedDict, closed=True):
    host: "str"
    """<p>The host name to connect to. Connect to this name, not to an IP address, because the TLS server name routes the session.</p>"""
    port: "int"
    """<p>The port to connect to.</p>"""
    username: "str"
    """<p>The user name to connect as.</p>"""
    database_name: "str"
    """<p>The name of the database to connect to.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BranchDatabaseConnection) -> dict:
    out: dict = {}
    out["Host"] = value["host"]
    out["Port"] = value["port"]
    out["Username"] = value["username"]
    out["DatabaseName"] = value["database_name"]
    return out


def deserialize_json(data: dict) -> BranchDatabaseConnection:
    out: BranchDatabaseConnection = {}  # type: ignore[typeddict-item]
    if data.get("Host") is not None:
        out["host"] = data["Host"]
    else:
        out["host"] = ""
    if data.get("Port") is not None:
        out["port"] = data["Port"]
    else:
        out["port"] = 0
    if data.get("Username") is not None:
        out["username"] = data["Username"]
    else:
        out["username"] = ""
    if data.get("DatabaseName") is not None:
        out["database_name"] = data["DatabaseName"]
    else:
        out["database_name"] = ""
    return out

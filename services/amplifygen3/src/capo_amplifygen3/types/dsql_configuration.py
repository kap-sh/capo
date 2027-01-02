"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DsqlConfiguration``."""

from typing_extensions import TypedDict


class DsqlConfiguration(TypedDict, closed=True):
    cluster_arn: "str"
    """<p>The Amazon Resource Name (ARN) of the Amazon Aurora DSQL cluster.</p>"""
    database_user: "str"
    """<p>The database user to connect as.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: DsqlConfiguration) -> dict:
    out: dict = {}
    out["ClusterArn"] = value["cluster_arn"]
    out["DatabaseUser"] = value["database_user"]
    return out


def _deserialize_json(data: dict) -> DsqlConfiguration:
    out: DsqlConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ClusterArn") is not None:
        out["cluster_arn"] = data["ClusterArn"]
    else:
        out["cluster_arn"] = ""
    if data.get("DatabaseUser") is not None:
        out["database_user"] = data["DatabaseUser"]
    else:
        out["database_user"] = ""
    return out

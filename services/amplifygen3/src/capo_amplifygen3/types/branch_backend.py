"""Generated from Smithy shape ``com.amazonaws.amplifygen3#BranchBackend``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.auth_config_document
    import capo_amplifygen3.types.branch_database_configuration
    import capo_amplifygen3.types.branch_database_connection
    import capo_amplifygen3.types.branch_database_usage
    import capo_amplifygen3.types.branch_status
    import capo_amplifygen3.types.branch_url


class BranchBackend(TypedDict, closed=True):
    url: NotRequired["capo_amplifygen3.types.branch_url.BranchUrl"]
    """<p>The URL of the branch's backend.</p>"""
    status: NotRequired["capo_amplifygen3.types.branch_status.BranchStatus"]
    """<p>The lifecycle status of the branch. Absent only when the status isn't one that this API recognizes.</p>"""
    database_config: NotRequired[
        "capo_amplifygen3.types.branch_database_configuration.BranchDatabaseConfiguration"
    ]
    """<p>The database settings that are in effect on the branch's database cluster. These are the settings that the most recent deployment applied, or the cluster's defaults if no deployment has set any. A deployment that changes them completes only after they are applied. They can differ from the environment's Backend.Database settings, which take effect at the next deployment. Absent before the branch has its own database cluster.</p>"""
    auth: NotRequired["capo_amplifygen3.types.auth_config_document.AuthConfigDocument"]
    """<p>The authentication settings of the branch's live deployment, as a JSON document. These can differ from the environment's Backend.Auth settings, which take effect at the next deployment. Absent when the live deployment's configuration has no authentication settings, or when no deployment with backend settings has gone live.</p>"""
    database_usage: NotRequired[
        "capo_amplifygen3.types.branch_database_usage.BranchDatabaseUsage"
    ]
    """<p>The latest usage sample of the branch's database. Absent before the first sample, or for a branch that was created by RestoreBranch.</p>"""
    database_connection: NotRequired[
        "capo_amplifygen3.types.branch_database_connection.BranchDatabaseConnection"
    ]
    """<p>The connection details for the branch's database. Absent when connections aren't available for the branch, or before the branch has a database.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: BranchBackend) -> dict:
    out: dict = {}
    if "url" in value:
        out["Url"] = value["url"]
    if "status" in value:
        import capo_amplifygen3.types.branch_status

        out["Status"] = capo_amplifygen3.types.branch_status.serialize_json(
            value["status"]
        )
    if "database_config" in value:
        import capo_amplifygen3.types.branch_database_configuration

        out["DatabaseConfig"] = (
            capo_amplifygen3.types.branch_database_configuration.serialize_json(
                value["database_config"]
            )
        )
    if "auth" in value:
        out["Auth"] = value["auth"]
    if "database_usage" in value:
        import capo_amplifygen3.types.branch_database_usage

        out["DatabaseUsage"] = (
            capo_amplifygen3.types.branch_database_usage.serialize_json(
                value["database_usage"]
            )
        )
    if "database_connection" in value:
        import capo_amplifygen3.types.branch_database_connection

        out["DatabaseConnection"] = (
            capo_amplifygen3.types.branch_database_connection.serialize_json(
                value["database_connection"]
            )
        )
    return out


def deserialize_json(data: dict) -> BranchBackend:
    out: BranchBackend = {}  # type: ignore[typeddict-item]
    if data.get("Url") is not None:
        out["url"] = data["Url"]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.branch_status

        out["status"] = capo_amplifygen3.types.branch_status.deserialize_json(
            data["Status"]
        )
    if data.get("DatabaseConfig") is not None:
        import capo_amplifygen3.types.branch_database_configuration

        out["database_config"] = (
            capo_amplifygen3.types.branch_database_configuration.deserialize_json(
                data["DatabaseConfig"]
            )
        )
    if data.get("Auth") is not None:
        out["auth"] = data["Auth"]
    if data.get("DatabaseUsage") is not None:
        import capo_amplifygen3.types.branch_database_usage

        out["database_usage"] = (
            capo_amplifygen3.types.branch_database_usage.deserialize_json(
                data["DatabaseUsage"]
            )
        )
    if data.get("DatabaseConnection") is not None:
        import capo_amplifygen3.types.branch_database_connection

        out["database_connection"] = (
            capo_amplifygen3.types.branch_database_connection.deserialize_json(
                data["DatabaseConnection"]
            )
        )
    return out

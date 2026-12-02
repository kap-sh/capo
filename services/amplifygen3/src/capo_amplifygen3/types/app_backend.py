"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppBackend``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.backend_database_usage
    import capo_amplifygen3.types.backend_status
    import capo_amplifygen3.types.migrations_directory


class AppBackend(TypedDict, closed=True):
    migrations_directory: NotRequired[
        "capo_amplifygen3.types.migrations_directory.MigrationsDirectory"
    ]
    """<p>The directory that contains the migration files, relative to the root of the source.</p>"""
    status: NotRequired["capo_amplifygen3.types.backend_status.BackendStatus"]
    """<p>The status of the app's backend. The backend is created asynchronously, so wait until the status is READY before you deploy. Absent when the status can't be read. An absent status doesn't indicate a failure.</p>"""
    database_usage: NotRequired[
        "capo_amplifygen3.types.backend_database_usage.BackendDatabaseUsage"
    ]
    """<p>The usage of the backend's databases. Absent when the usage can't be read.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AppBackend) -> dict:
    out: dict = {}
    if "migrations_directory" in value:
        out["MigrationsDirectory"] = value["migrations_directory"]
    if "status" in value:
        import capo_amplifygen3.types.backend_status

        out["Status"] = capo_amplifygen3.types.backend_status.serialize_json(
            value["status"]
        )
    if "database_usage" in value:
        import capo_amplifygen3.types.backend_database_usage

        out["DatabaseUsage"] = (
            capo_amplifygen3.types.backend_database_usage.serialize_json(
                value["database_usage"]
            )
        )
    return out


def deserialize_json(data: dict) -> AppBackend:
    out: AppBackend = {}  # type: ignore[typeddict-item]
    if data.get("MigrationsDirectory") is not None:
        out["migrations_directory"] = data["MigrationsDirectory"]
    if data.get("Status") is not None:
        import capo_amplifygen3.types.backend_status

        out["status"] = capo_amplifygen3.types.backend_status.deserialize_json(
            data["Status"]
        )
    if data.get("DatabaseUsage") is not None:
        import capo_amplifygen3.types.backend_database_usage

        out["database_usage"] = (
            capo_amplifygen3.types.backend_database_usage.deserialize_json(
                data["DatabaseUsage"]
            )
        )
    return out

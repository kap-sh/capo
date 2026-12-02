"""Generated from Smithy shape ``com.amazonaws.amplifygen3#AppBackendRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.migrations_directory


class AppBackendRequest(TypedDict, closed=True):
    migrations_directory: NotRequired[
        "capo_amplifygen3.types.migrations_directory.MigrationsDirectory"
    ]
    """<p>The directory that contains the migration files, relative to the root of the source. The default is migrations. Specify an empty string to reset to the default.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: AppBackendRequest) -> dict:
    out: dict = {}
    if "migrations_directory" in value:
        out["MigrationsDirectory"] = value["migrations_directory"]
    return out


def deserialize_json(data: dict) -> AppBackendRequest:
    out: AppBackendRequest = {}  # type: ignore[typeddict-item]
    if data.get("MigrationsDirectory") is not None:
        out["migrations_directory"] = data["MigrationsDirectory"]
    return out

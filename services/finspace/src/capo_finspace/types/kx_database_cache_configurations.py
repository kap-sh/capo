"""Generated from Smithy shape ``com.amazonaws.finspace#KxDatabaseCacheConfigurations``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_finspace.types.kx_database_cache_configuration

KxDatabaseCacheConfigurations: TypeAlias = list[
    "capo_finspace.types.kx_database_cache_configuration.KxDatabaseCacheConfiguration"
]


# --- restJson1 ser/de ---
def _serialize_json(value: KxDatabaseCacheConfigurations) -> list:
    import capo_finspace.types.kx_database_cache_configuration

    out: list = []
    for item in value:
        out.append(
            capo_finspace.types.kx_database_cache_configuration._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> KxDatabaseCacheConfigurations:
    import capo_finspace.types.kx_database_cache_configuration

    out: KxDatabaseCacheConfigurations = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_finspace.types.kx_database_cache_configuration._deserialize_json(item)
        )
    return out

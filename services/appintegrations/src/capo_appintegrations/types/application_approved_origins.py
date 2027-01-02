"""Generated from Smithy shape ``com.amazonaws.appintegrations#ApplicationApprovedOrigins``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_appintegrations.types.application_trusted_source

ApplicationApprovedOrigins: TypeAlias = list[
    "capo_appintegrations.types.application_trusted_source.ApplicationTrustedSource"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ApplicationApprovedOrigins) -> list:
    return list(value)


def _deserialize_json(data: list) -> ApplicationApprovedOrigins:
    return [item for item in data if item is not None]

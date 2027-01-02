"""Generated from Smithy shape ``com.amazonaws.qbusiness#ClientIdsForOIDC``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_qbusiness.types.client_id_for_oidc

ClientIdsForOIDC: TypeAlias = list[
    "capo_qbusiness.types.client_id_for_oidc.ClientIdForOIDC"
]


# --- restJson1 ser/de ---
def _serialize_json(value: ClientIdsForOIDC) -> list:
    return list(value)


def _deserialize_json(data: list) -> ClientIdsForOIDC:
    return [item for item in data if item is not None]

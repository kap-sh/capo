"""Generated from Smithy shape ``com.amazonaws.signerdata#RevokedEntities``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_signer_data.types.revoked_entity

RevokedEntities: TypeAlias = list["capo_signer_data.types.revoked_entity.RevokedEntity"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> RevokedEntities:
    return [item for item in data if item is not None]

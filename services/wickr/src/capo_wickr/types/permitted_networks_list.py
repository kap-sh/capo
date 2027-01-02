"""Generated from Smithy shape ``com.amazonaws.wickr#PermittedNetworksList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.network_id

PermittedNetworksList: TypeAlias = list["capo_wickr.types.network_id.NetworkId"]


# --- restJson1 ser/de ---
def _serialize_json(value: PermittedNetworksList) -> list:
    return list(value)


def _deserialize_json(data: list) -> PermittedNetworksList:
    return [item for item in data if item is not None]

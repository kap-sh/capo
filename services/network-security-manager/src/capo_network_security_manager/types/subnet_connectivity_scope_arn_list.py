"""Generated from Smithy shape ``com.amazonaws.networksecuritymanager#SubnetConnectivityScopeArnList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_network_security_manager.types.arn

SubnetConnectivityScopeArnList: TypeAlias = list[
    "capo_network_security_manager.types.arn.Arn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: SubnetConnectivityScopeArnList) -> list:
    return list(value)


def _deserialize_json(data: list) -> SubnetConnectivityScopeArnList:
    return [item for item in data if item is not None]

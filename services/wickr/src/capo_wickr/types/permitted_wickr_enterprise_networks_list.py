"""Generated from Smithy shape ``com.amazonaws.wickr#PermittedWickrEnterpriseNetworksList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_wickr.types.permitted_wickr_enterprise_network

PermittedWickrEnterpriseNetworksList: TypeAlias = list[
    "capo_wickr.types.permitted_wickr_enterprise_network.PermittedWickrEnterpriseNetwork"
]


# --- restJson1 ser/de ---
def _serialize_json(value: PermittedWickrEnterpriseNetworksList) -> list:
    import capo_wickr.types.permitted_wickr_enterprise_network

    out: list = []
    for item in value:
        out.append(
            capo_wickr.types.permitted_wickr_enterprise_network._serialize_json(item)
        )
    return out


def _deserialize_json(data: list) -> PermittedWickrEnterpriseNetworksList:
    import capo_wickr.types.permitted_wickr_enterprise_network

    out: PermittedWickrEnterpriseNetworksList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_wickr.types.permitted_wickr_enterprise_network._deserialize_json(item)
        )
    return out

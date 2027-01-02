"""Generated from Smithy shape ``com.amazonaws.securityagent#PrivateConnectionList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securityagent.types.private_connection_summary

PrivateConnectionList: TypeAlias = list[
    "capo_securityagent.types.private_connection_summary.PrivateConnectionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PrivateConnectionList:
    import capo_securityagent.types.private_connection_summary

    out: PrivateConnectionList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_securityagent.types.private_connection_summary._deserialize_json(item)
        )
    return out

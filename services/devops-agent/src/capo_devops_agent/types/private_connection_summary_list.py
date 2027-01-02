"""Generated from Smithy shape ``com.amazonaws.devopsagent#PrivateConnectionSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_devops_agent.types.private_connection_summary

PrivateConnectionSummaryList: TypeAlias = list[
    "capo_devops_agent.types.private_connection_summary.PrivateConnectionSummary"
]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> PrivateConnectionSummaryList:
    import capo_devops_agent.types.private_connection_summary

    out: PrivateConnectionSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_devops_agent.types.private_connection_summary._deserialize_json(item)
        )
    return out

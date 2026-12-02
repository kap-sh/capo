"""Generated from Smithy shape ``com.amazonaws.amplifygen3#DeploymentSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_amplifygen3.types.deployment_summary

DeploymentSummaryList: TypeAlias = list[
    "capo_amplifygen3.types.deployment_summary.DeploymentSummary"
]


# --- restJson1 ser/de ---
def serialize_json(value: DeploymentSummaryList) -> list:
    import capo_amplifygen3.types.deployment_summary

    out: list = []
    for item in value:
        out.append(capo_amplifygen3.types.deployment_summary.serialize_json(item))
    return out


def deserialize_json(data: list) -> DeploymentSummaryList:
    import capo_amplifygen3.types.deployment_summary

    out: DeploymentSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_amplifygen3.types.deployment_summary.deserialize_json(item))
    return out

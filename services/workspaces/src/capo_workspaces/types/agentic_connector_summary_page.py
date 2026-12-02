"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticConnectorSummaryPage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_connector_summary

AgenticConnectorSummaryPage: TypeAlias = list[
    "capo_workspaces.types.agentic_connector_summary.AgenticConnectorSummary"
]


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: AgenticConnectorSummaryPage) -> list:
    import capo_workspaces.types.agentic_connector_summary

    out: list = []
    for item in value:
        out.append(
            capo_workspaces.types.agentic_connector_summary.serialize_aws_json_1_1(item)
        )
    return out


def deserialize_aws_json_1_1(data: list) -> AgenticConnectorSummaryPage:
    import capo_workspaces.types.agentic_connector_summary

    out: AgenticConnectorSummaryPage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_connector_summary.deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: AgenticConnectorSummaryPage) -> list:
    import capo_workspaces.types.agentic_connector_summary

    out: list = []
    for item in value:
        out.append(capo_workspaces.types.agentic_connector_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> AgenticConnectorSummaryPage:
    import capo_workspaces.types.agentic_connector_summary

    out: AgenticConnectorSummaryPage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_connector_summary.deserialize_cbor(item)
        )
    return out

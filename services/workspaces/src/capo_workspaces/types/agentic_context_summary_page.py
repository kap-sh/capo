"""Generated from Smithy shape ``com.amazonaws.workspaces#AgenticContextSummaryPage``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_context_summary

AgenticContextSummaryPage: TypeAlias = list[
    "capo_workspaces.types.agentic_context_summary.AgenticContextSummary"
]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: list) -> AgenticContextSummaryPage:
    import capo_workspaces.types.agentic_context_summary

    out: AgenticContextSummaryPage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_context_summary._deserialize_aws_json_1_1(
                item
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: list) -> AgenticContextSummaryPage:
    import capo_workspaces.types.agentic_context_summary

    out: AgenticContextSummaryPage = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_workspaces.types.agentic_context_summary._deserialize_cbor(item)
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.workspaces#ListAgenticPersonaConfigurationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.agentic_persona_configuration_summary_page
    import capo_workspaces.types.pagination_token


class ListAgenticPersonaConfigurationsResult(TypedDict, closed=True):
    agentic_persona_configuration_summaries: "capo_workspaces.types.agentic_persona_configuration_summary_page.AgenticPersonaConfigurationSummaryPage"
    """<p>The agentic persona configuration summaries.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>The token to use to retrieve the next page of results, or null if there are no more results.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListAgenticPersonaConfigurationsResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_persona_configuration_summary_page

    out["AgenticPersonaConfigurationSummaries"] = (
        capo_workspaces.types.agentic_persona_configuration_summary_page.serialize_aws_json_1_1(
            value["agentic_persona_configuration_summaries"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListAgenticPersonaConfigurationsResult:
    out: ListAgenticPersonaConfigurationsResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticPersonaConfigurationSummaries") is not None:
        import capo_workspaces.types.agentic_persona_configuration_summary_page

        out["agentic_persona_configuration_summaries"] = (
            capo_workspaces.types.agentic_persona_configuration_summary_page.deserialize_aws_json_1_1(
                data["AgenticPersonaConfigurationSummaries"]
            )
        )
    else:
        out["agentic_persona_configuration_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListAgenticPersonaConfigurationsResult) -> dict:
    out: dict = {}
    import capo_workspaces.types.agentic_persona_configuration_summary_page

    out["AgenticPersonaConfigurationSummaries"] = (
        capo_workspaces.types.agentic_persona_configuration_summary_page.serialize_cbor(
            value["agentic_persona_configuration_summaries"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListAgenticPersonaConfigurationsResult:
    out: ListAgenticPersonaConfigurationsResult = {}  # type: ignore[typeddict-item]
    if data.get("AgenticPersonaConfigurationSummaries") is not None:
        import capo_workspaces.types.agentic_persona_configuration_summary_page

        out["agentic_persona_configuration_summaries"] = (
            capo_workspaces.types.agentic_persona_configuration_summary_page.deserialize_cbor(
                data["AgenticPersonaConfigurationSummaries"]
            )
        )
    else:
        out["agentic_persona_configuration_summaries"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

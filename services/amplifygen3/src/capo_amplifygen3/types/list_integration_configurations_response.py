"""Generated from Smithy shape ``com.amazonaws.amplifygen3#ListIntegrationConfigurationsResponse``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_amplifygen3.types.integration_configuration_summary_list
    import capo_amplifygen3.types.next_token


class ListIntegrationConfigurationsResponse(TypedDict, closed=True):
    integration_configurations: "capo_amplifygen3.types.integration_configuration_summary_list.IntegrationConfigurationSummaryList"
    """<p>The integration configurations.</p>"""
    next_token: NotRequired["capo_amplifygen3.types.next_token.NextToken"]
    """<p>The pagination token returned in a previous response, used to retrieve the next page of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListIntegrationConfigurationsResponse:
    out: ListIntegrationConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("IntegrationConfigurations") is not None:
        import capo_amplifygen3.types.integration_configuration_summary_list

        out["integration_configurations"] = (
            capo_amplifygen3.types.integration_configuration_summary_list._deserialize_json(
                data["IntegrationConfigurations"]
            )
        )
    else:
        out["integration_configurations"] = []
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


def _redact_sensitive(value: ListIntegrationConfigurationsResponse) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "integration_configurations" in value:
        import capo_amplifygen3.types.integration_configuration_summary_list

        out["integration_configurations"] = (
            capo_amplifygen3.types.integration_configuration_summary_list._redact_sensitive(
                value["integration_configurations"]
            )
        )
    return out

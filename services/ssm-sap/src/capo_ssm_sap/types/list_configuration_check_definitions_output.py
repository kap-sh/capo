"""Generated from Smithy shape ``com.amazonaws.ssmsap#ListConfigurationCheckDefinitionsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.configuration_check_definition_list
    import capo_ssm_sap.types.next_token


class ListConfigurationCheckDefinitionsOutput(TypedDict, closed=True):
    configuration_checks: NotRequired[
        "capo_ssm_sap.types.configuration_check_definition_list.ConfigurationCheckDefinitionList"
    ]
    """<p>The configuration check types supported by AWS Systems Manager for SAP.</p>"""
    next_token: NotRequired["capo_ssm_sap.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfigurationCheckDefinitionsOutput:
    out: ListConfigurationCheckDefinitionsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationChecks") is not None:
        import capo_ssm_sap.types.configuration_check_definition_list

        out["configuration_checks"] = (
            capo_ssm_sap.types.configuration_check_definition_list._deserialize_json(
                data["ConfigurationChecks"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

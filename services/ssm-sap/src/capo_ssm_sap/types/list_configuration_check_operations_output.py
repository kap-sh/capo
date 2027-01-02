"""Generated from Smithy shape ``com.amazonaws.ssmsap#ListConfigurationCheckOperationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.configuration_check_operation_list
    import capo_ssm_sap.types.next_token


class ListConfigurationCheckOperationsOutput(TypedDict, closed=True):
    configuration_check_operations: NotRequired[
        "capo_ssm_sap.types.configuration_check_operation_list.ConfigurationCheckOperationList"
    ]
    """<p>The configuration check operations performed by AWS Systems Manager for SAP.</p>"""
    next_token: NotRequired["capo_ssm_sap.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfigurationCheckOperationsOutput:
    out: ListConfigurationCheckOperationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationCheckOperations") is not None:
        import capo_ssm_sap.types.configuration_check_operation_list

        out["configuration_check_operations"] = (
            capo_ssm_sap.types.configuration_check_operation_list._deserialize_json(
                data["ConfigurationCheckOperations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

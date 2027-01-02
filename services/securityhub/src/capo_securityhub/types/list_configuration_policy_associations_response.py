"""Generated from Smithy shape ``com.amazonaws.securityhub#ListConfigurationPolicyAssociationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.configuration_policy_association_summary_list
    import capo_securityhub.types.next_token


class ListConfigurationPolicyAssociationsResponse(TypedDict, closed=True):
    configuration_policy_association_summaries: NotRequired[
        "capo_securityhub.types.configuration_policy_association_summary_list.ConfigurationPolicyAssociationSummaryList"
    ]
    """<p> An object that contains the details of each configuration policy association that’s returned in a <code>ListConfigurationPolicyAssociations</code> request. </p>"""
    next_token: NotRequired["capo_securityhub.types.next_token.NextToken"]
    """<p> The <code>NextToken</code> value to include in the next <code>ListConfigurationPolicyAssociations</code> request. When the results of a <code>ListConfigurationPolicyAssociations</code> request exceed <code>MaxResults</code>, this value can be used to retrieve the next page of results. This value is <code>null</code> when there are no more results to return. </p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListConfigurationPolicyAssociationsResponse:
    out: ListConfigurationPolicyAssociationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("ConfigurationPolicyAssociationSummaries") is not None:
        import capo_securityhub.types.configuration_policy_association_summary_list

        out["configuration_policy_association_summaries"] = (
            capo_securityhub.types.configuration_policy_association_summary_list._deserialize_json(
                data["ConfigurationPolicyAssociationSummaries"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

"""Generated from Smithy shape ``com.amazonaws.workmail#ListAvailabilityConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workmail.types.availability_configuration_list
    import capo_workmail.types.next_token


class ListAvailabilityConfigurationsResponse(TypedDict, closed=True):
    availability_configurations: NotRequired[
        "capo_workmail.types.availability_configuration_list.AvailabilityConfigurationList"
    ]
    """<p>The list of <code>AvailabilityConfiguration</code>'s that exist for the specified WorkMail organization.</p>"""
    next_token: NotRequired["capo_workmail.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. The value is <code>null</code> when there are no further results to return.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListAvailabilityConfigurationsResponse:
    out: ListAvailabilityConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("AvailabilityConfigurations") is not None:
        import capo_workmail.types.availability_configuration_list

        out["availability_configurations"] = (
            capo_workmail.types.availability_configuration_list._deserialize_aws_json_1_1(
                data["AvailabilityConfigurations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

"""Generated from Smithy shape ``com.amazonaws.fis#ListExperimentTargetAccountConfigurationsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_target_account_configuration_list
    import capo_fis.types.next_token


class ListExperimentTargetAccountConfigurationsResponse(TypedDict, closed=True):
    target_account_configurations: NotRequired[
        "capo_fis.types.experiment_target_account_configuration_list.ExperimentTargetAccountConfigurationList"
    ]
    """<p>The target account configurations.</p>"""
    next_token: NotRequired["capo_fis.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListExperimentTargetAccountConfigurationsResponse:
    out: ListExperimentTargetAccountConfigurationsResponse = {}  # type: ignore[typeddict-item]
    if data.get("targetAccountConfigurations") is not None:
        import capo_fis.types.experiment_target_account_configuration_list

        out["target_account_configurations"] = (
            capo_fis.types.experiment_target_account_configuration_list._deserialize_json(
                data["targetAccountConfigurations"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

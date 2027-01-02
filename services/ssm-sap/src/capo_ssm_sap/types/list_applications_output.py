"""Generated from Smithy shape ``com.amazonaws.ssmsap#ListApplicationsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm_sap.types.application_summary_list
    import capo_ssm_sap.types.next_token


class ListApplicationsOutput(TypedDict, closed=True):
    applications: NotRequired[
        "capo_ssm_sap.types.application_summary_list.ApplicationSummaryList"
    ]
    """<p>The applications registered with AWS Systems Manager for SAP.</p>"""
    next_token: NotRequired["capo_ssm_sap.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is null when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListApplicationsOutput:
    out: ListApplicationsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Applications") is not None:
        import capo_ssm_sap.types.application_summary_list

        out["applications"] = (
            capo_ssm_sap.types.application_summary_list._deserialize_json(
                data["Applications"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

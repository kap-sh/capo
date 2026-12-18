"""Generated from Smithy shape ``com.amazonaws.appconfig#ListExperimentRunsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appconfig.types.experiment_run_status
    import capo_appconfig.types.identifier
    import capo_appconfig.types.max_results
    import capo_appconfig.types.next_token


class ListExperimentRunsRequest(TypedDict, closed=True):
    application_identifier: "capo_appconfig.types.identifier.Identifier"
    """<p>The application ID or name.</p>"""
    experiment_definition_identifier: "capo_appconfig.types.identifier.Identifier"
    """<p>The experiment definition ID or name.</p>"""
    max_results: NotRequired["capo_appconfig.types.max_results.MaxResults"]
    """<p>The maximum number of items to return.</p>"""
    next_token: NotRequired["capo_appconfig.types.next_token.NextToken"]
    """<p>A token to start the list from a previously truncated response.</p>"""
    status: NotRequired[
        "capo_appconfig.types.experiment_run_status.ExperimentRunStatus"
    ]
    """<p>A filter for the experiment run status.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: ListExperimentRunsRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> ListExperimentRunsRequest:
    out: ListExperimentRunsRequest = {}  # type: ignore[typeddict-item]
    if data.get("ApplicationIdentifier") is not None:
        out["application_identifier"] = data["ApplicationIdentifier"]
    else:
        out["application_identifier"] = ""
    if data.get("ExperimentDefinitionIdentifier") is not None:
        out["experiment_definition_identifier"] = data["ExperimentDefinitionIdentifier"]
    else:
        out["experiment_definition_identifier"] = ""
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("Status") is not None:
        import capo_appconfig.types.experiment_run_status

        out["status"] = capo_appconfig.types.experiment_run_status.deserialize_json(
            data["Status"]
        )
    return out

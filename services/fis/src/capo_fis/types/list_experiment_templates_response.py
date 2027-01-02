"""Generated from Smithy shape ``com.amazonaws.fis#ListExperimentTemplatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_fis.types.experiment_template_summary_list
    import capo_fis.types.next_token


class ListExperimentTemplatesResponse(TypedDict, closed=True):
    experiment_templates: NotRequired[
        "capo_fis.types.experiment_template_summary_list.ExperimentTemplateSummaryList"
    ]
    """<p>The experiment templates.</p>"""
    next_token: NotRequired["capo_fis.types.next_token.NextToken"]
    """<p>The token to use to retrieve the next page of results. This value is <code>null</code> when there are no more results to return.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListExperimentTemplatesResponse:
    out: ListExperimentTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("experimentTemplates") is not None:
        import capo_fis.types.experiment_template_summary_list

        out["experiment_templates"] = (
            capo_fis.types.experiment_template_summary_list._deserialize_json(
                data["experimentTemplates"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

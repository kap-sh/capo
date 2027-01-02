"""Generated from Smithy shape ``com.amazonaws.migrationhuborchestrator#ListTemplateStepsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_migrationhuborchestrator.types.next_token
    import capo_migrationhuborchestrator.types.template_step_summary_list


class ListTemplateStepsResponse(TypedDict, closed=True):
    next_token: NotRequired["capo_migrationhuborchestrator.types.next_token.NextToken"]
    """<p>The pagination token.</p>"""
    template_step_summary_list: NotRequired[
        "capo_migrationhuborchestrator.types.template_step_summary_list.TemplateStepSummaryList"
    ]
    """<p>The list of summaries of steps in a template.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListTemplateStepsResponse:
    out: ListTemplateStepsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("templateStepSummaryList") is not None:
        import capo_migrationhuborchestrator.types.template_step_summary_list

        out["template_step_summary_list"] = (
            capo_migrationhuborchestrator.types.template_step_summary_list._deserialize_json(
                data["templateStepSummaryList"]
            )
        )
    return out

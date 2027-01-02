"""Generated from Smithy shape ``com.amazonaws.iot#ListJobTemplatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.job_template_summary_list
    import capo_iot.types.next_token


class ListJobTemplatesResponse(TypedDict, closed=True):
    job_templates: NotRequired[
        "capo_iot.types.job_template_summary_list.JobTemplateSummaryList"
    ]
    """<p>A list of objects that contain information about the job templates.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token for the next set of results, or <b>null</b> if there are no additional results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListJobTemplatesResponse:
    out: ListJobTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("jobTemplates") is not None:
        import capo_iot.types.job_template_summary_list

        out["job_templates"] = (
            capo_iot.types.job_template_summary_list._deserialize_json(
                data["jobTemplates"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

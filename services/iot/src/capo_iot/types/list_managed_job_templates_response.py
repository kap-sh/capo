"""Generated from Smithy shape ``com.amazonaws.iot#ListManagedJobTemplatesResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iot.types.managed_job_templates_summary_list
    import capo_iot.types.next_token


class ListManagedJobTemplatesResponse(TypedDict, closed=True):
    managed_job_templates: NotRequired[
        "capo_iot.types.managed_job_templates_summary_list.ManagedJobTemplatesSummaryList"
    ]
    """<p>A list of managed job templates that are returned.</p>"""
    next_token: NotRequired["capo_iot.types.next_token.NextToken"]
    """<p>The token to retrieve the next set of results.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ListManagedJobTemplatesResponse:
    out: ListManagedJobTemplatesResponse = {}  # type: ignore[typeddict-item]
    if data.get("managedJobTemplates") is not None:
        import capo_iot.types.managed_job_templates_summary_list

        out["managed_job_templates"] = (
            capo_iot.types.managed_job_templates_summary_list._deserialize_json(
                data["managedJobTemplates"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

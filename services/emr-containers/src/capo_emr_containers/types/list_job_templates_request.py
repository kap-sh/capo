"""Generated from Smithy shape ``com.amazonaws.emrcontainers#ListJobTemplatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr_containers.types.date
    import capo_emr_containers.types.java_integer
    import capo_emr_containers.types.next_token


class ListJobTemplatesRequest(TypedDict, closed=True):
    created_after: NotRequired["capo_emr_containers.types.date.Date"]
    """<p>The date and time after which the job templates were created.</p>"""
    created_before: NotRequired["capo_emr_containers.types.date.Date"]
    """<p> The date and time before which the job templates were created.</p>"""
    max_results: NotRequired["capo_emr_containers.types.java_integer.JavaInteger"]
    """<p> The maximum number of job templates that can be listed.</p>"""
    next_token: NotRequired["capo_emr_containers.types.next_token.NextToken"]
    """<p> The token for the next set of job templates to return.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListJobTemplatesRequest) -> dict:
    out: dict = {}
    return out

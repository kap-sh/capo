"""Generated from Smithy shape ``com.amazonaws.entityresolution#ListIdMappingJobsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_entityresolution.types.entity_name_or_id_mapping_workflow_arn
    import capo_entityresolution.types.next_token


class ListIdMappingJobsInput(TypedDict, closed=True):
    workflow_name: "capo_entityresolution.types.entity_name_or_id_mapping_workflow_arn.EntityNameOrIdMappingWorkflowArn"
    """<p>The name of the workflow to be retrieved.</p>"""
    next_token: NotRequired["capo_entityresolution.types.next_token.NextToken"]
    """<p>The pagination token from the previous API call.</p>"""
    max_results: NotRequired["int"]
    """<p>The maximum number of objects returned per page.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: ListIdMappingJobsInput) -> dict:
    out: dict = {}
    return out

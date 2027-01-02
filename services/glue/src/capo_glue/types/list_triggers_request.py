"""Generated from Smithy shape ``com.amazonaws.glue#ListTriggersRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.generic_string
    import capo_glue.types.name_string
    import capo_glue.types.orchestration_page_size200
    import capo_glue.types.tags_map


class ListTriggersRequest(TypedDict, closed=True):
    next_token: NotRequired["capo_glue.types.generic_string.GenericString"]
    """<p>A continuation token, if this is a continuation request.</p>"""
    dependent_job_name: NotRequired["capo_glue.types.name_string.NameString"]
    """<p> The name of the job for which to retrieve triggers. The trigger that can start this job is returned. If there is no such trigger, all triggers are returned.</p>"""
    max_results: NotRequired[
        "capo_glue.types.orchestration_page_size200.OrchestrationPageSize200"
    ]
    """<p>The maximum size of a list to return.</p>"""
    tags: NotRequired["capo_glue.types.tags_map.TagsMap"]
    """<p>Specifies to return only these tagged resources.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListTriggersRequest) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "dependent_job_name" in value:
        out["DependentJobName"] = value["dependent_job_name"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "tags" in value:
        import capo_glue.types.tags_map

        out["Tags"] = capo_glue.types.tags_map._serialize_aws_json_1_1(value["tags"])
    return out

"""Generated from Smithy shape ``com.amazonaws.connect#SearchTaskTemplatesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_connect.types.instance_id
    import capo_connect.types.max_result100
    import capo_connect.types.next_token2500
    import capo_connect.types.task_template_search_criteria
    import capo_connect.types.task_template_search_filter


class SearchTaskTemplatesRequest(TypedDict, closed=True):
    instance_id: "capo_connect.types.instance_id.InstanceId"
    """<p>The identifier of the Connect Customer instance. You can <a href="https://docs.aws.amazon.com/connect/latest/adminguide/find-instance-arn.html">find the instance ID</a> in the Amazon Resource Name (ARN) of the instance.</p>"""
    next_token: NotRequired["capo_connect.types.next_token2500.NextToken2500"]
    """<p>The token for the next set of results. Use the value returned in the previous response in the next request to retrieve the next set of results.</p>"""
    max_results: NotRequired["capo_connect.types.max_result100.MaxResult100"]
    """<p>The maximum number of results to return per page.</p>"""
    search_filter: NotRequired[
        "capo_connect.types.task_template_search_filter.TaskTemplateSearchFilter"
    ]
    """<p>Filters to be applied to search results.</p>"""
    search_criteria: NotRequired[
        "capo_connect.types.task_template_search_criteria.TaskTemplateSearchCriteria"
    ]
    """<p>The search criteria to be used to return task templates. Supports STARTS_WITH, CONTAINS, EXACT, and RELEVANCE comparison types.</p> <note> <p>The <code>name</code> and <code>description</code> fields support "contains" queries with a minimum of 2 characters and a maximum of 25 characters. Any queries with character lengths outside of this range will throw invalid results. </p> </note> <p>The <code>RELEVANCE</code> comparison type cannot find words that are not separated by a supported delimiter. Supported delimiters include space, tab, newline, hyphen, forward slash, and backslash. They also include pipe, parentheses, brackets, and curly braces. Other supported delimiters are <code><</code>, <code>></code>, <code>"</code>, <code>!</code>, <code>?</code>, <code>#</code>, <code>@</code>, <code>&</code>, <code>*</code>, <code>+</code>, <code>=</code>, <code>%</code>, <code>^</code>, <code>~</code>, comma, and semicolon.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SearchTaskTemplatesRequest) -> dict:
    out: dict = {}
    out["InstanceId"] = value["instance_id"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "search_filter" in value:
        import capo_connect.types.task_template_search_filter

        out["SearchFilter"] = (
            capo_connect.types.task_template_search_filter._serialize_json(
                value["search_filter"]
            )
        )
    if "search_criteria" in value:
        import capo_connect.types.task_template_search_criteria

        out["SearchCriteria"] = (
            capo_connect.types.task_template_search_criteria._serialize_json(
                value["search_criteria"]
            )
        )
    return out

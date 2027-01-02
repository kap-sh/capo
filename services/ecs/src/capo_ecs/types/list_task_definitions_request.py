"""Generated from Smithy shape ``com.amazonaws.ecs#ListTaskDefinitionsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecs.types.boxed_integer
    import capo_ecs.types.sort_order
    import capo_ecs.types.string
    import capo_ecs.types.task_definition_status


class ListTaskDefinitionsRequest(TypedDict, closed=True):
    family_prefix: NotRequired["capo_ecs.types.string.String"]
    """<p>The full family name to filter the <code>ListTaskDefinitions</code> results with. Specifying a <code>familyPrefix</code> limits the listed task definitions to task definition revisions that belong to that family.</p>"""
    status: NotRequired["capo_ecs.types.task_definition_status.TaskDefinitionStatus"]
    """<p>The task definition status to filter the <code>ListTaskDefinitions</code> results with. By default, only <code>ACTIVE</code> task definitions are listed. By setting this parameter to <code>INACTIVE</code>, you can view task definitions that are <code>INACTIVE</code> as long as an active task or service still references them. If you paginate the resulting output, be sure to keep the <code>status</code> value constant in each subsequent request.</p>"""
    sort: NotRequired["capo_ecs.types.sort_order.SortOrder"]
    """<p>The order to sort the results in. Valid values are <code>ASC</code> and <code>DESC</code>. By default, (<code>ASC</code>) task definitions are listed lexicographically by family name and in ascending numerical order by revision so that the newest task definitions in a family are listed last. Setting this parameter to <code>DESC</code> reverses the sort order on family name and revision. This is so that the newest task definitions in a family are listed first.</p>"""
    next_token: NotRequired["capo_ecs.types.string.String"]
    """<p>The <code>nextToken</code> value returned from a <code>ListTaskDefinitions</code> request indicating that more results are available to fulfill the request and further calls will be needed. If <code>maxResults</code> was provided, it is possible the number of results to be fewer than <code>maxResults</code>.</p> <note> <p>This token should be treated as an opaque identifier that is only used to retrieve the next items in a list and not for other programmatic purposes.</p> </note>"""
    max_results: NotRequired["capo_ecs.types.boxed_integer.BoxedInteger"]
    """<p>The maximum number of task definition results that <code>ListTaskDefinitions</code> returned in paginated output. When this parameter is used, <code>ListTaskDefinitions</code> only returns <code>maxResults</code> results in a single page along with a <code>nextToken</code> response element. The remaining results of the initial request can be seen by sending another <code>ListTaskDefinitions</code> request with the returned <code>nextToken</code> value. This value can be between 1 and 100. If this parameter isn't used, then <code>ListTaskDefinitions</code> returns up to 100 results and a <code>nextToken</code> value if applicable.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListTaskDefinitionsRequest) -> dict:
    out: dict = {}
    if "family_prefix" in value:
        out["familyPrefix"] = value["family_prefix"]
    if "status" in value:
        import capo_ecs.types.task_definition_status

        out["status"] = capo_ecs.types.task_definition_status._serialize_aws_json_1_1(
            value["status"]
        )
    if "sort" in value:
        import capo_ecs.types.sort_order

        out["sort"] = capo_ecs.types.sort_order._serialize_aws_json_1_1(value["sort"])
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out

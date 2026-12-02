"""Generated from Smithy shape ``com.amazonaws.assurance#ListEnabledFrameworksInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.enabled_framework_filter_list
    import capo_assurance.types.environment_arn
    import capo_assurance.types.max_results
    import capo_assurance.types.pagination_token
    import capo_assurance.types.project_name


class ListEnabledFrameworksInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    project: NotRequired["capo_assurance.types.project_name.ProjectName"]
    """<p>The project to list enabled frameworks for. Each request is scoped to one project.</p>"""
    filters: NotRequired[
        "capo_assurance.types.enabled_framework_filter_list.EnabledFrameworkFilterList"
    ]
    """<p>The response filter criteria. Optional. See <code>EnabledFrameworkFilterName</code> for the filterable attributes. A result must match every attribute you name, and matches if it equals any of the values you give for that attribute. Omitting <code>filters</code> returns every enabled framework in the environment.</p> <p>A criterion whose value matches nothing returns an empty page.</p> <p>When you supply a single-valued <code>project</code> criterion alongside the <code>project</code> parameter, both values must match. If they differ, the response is empty.</p>"""
    max_results: NotRequired["capo_assurance.types.max_results.MaxResults"]
    """<p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListEnabledFrameworksInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    if "project" in value:
        out["project"] = value["project"]
    if "filters" in value:
        import capo_assurance.types.enabled_framework_filter_list

        out["filters"] = (
            capo_assurance.types.enabled_framework_filter_list.serialize_cbor(
                value["filters"]
            )
        )
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListEnabledFrameworksInput:
    out: ListEnabledFrameworksInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    if data.get("filters") is not None:
        import capo_assurance.types.enabled_framework_filter_list

        out["filters"] = (
            capo_assurance.types.enabled_framework_filter_list.deserialize_cbor(
                data["filters"]
            )
        )
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

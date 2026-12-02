"""Generated from Smithy shape ``com.amazonaws.assurance#ListEvidenceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.environment_arn
    import capo_assurance.types.evidence_filter_list
    import capo_assurance.types.max_results
    import capo_assurance.types.pagination_token
    import capo_assurance.types.project_name


class ListEvidenceInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The ARN of this governance environment.</p>"""
    max_results: NotRequired["capo_assurance.types.max_results.MaxResults"]
    """<p>The maximum number of records to return on one page. If you omit it, the operation uses its default page size. If more records are available, use the <code>nextToken</code> value from the response to get the next page.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results. If the value is null, there are no more results to return.</p>"""
    project: "capo_assurance.types.project_name.ProjectName"
    """<p>The project to list evidence for. Each request is scoped to one project.</p>"""
    filters: NotRequired["capo_assurance.types.evidence_filter_list.EvidenceFilterList"]
    """<p>The response filter criteria. Optional. See <code>EvidenceFilterName</code> for the filterable attributes. A result must match every attribute you name, and matches if it equals any of the values you give for that attribute. Omitting <code>filters</code> returns every evidence item in scope.</p> <p>The <code>framework</code>, <code>framework-version</code>, and <code>control-id</code> filters match an evidence item when one of its linked controls matches all of them.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListEvidenceInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    out["project"] = value["project"]
    if "filters" in value:
        import capo_assurance.types.evidence_filter_list

        out["filters"] = capo_assurance.types.evidence_filter_list.serialize_cbor(
            value["filters"]
        )
    return out


def deserialize_cbor(data: dict) -> ListEvidenceInput:
    out: ListEvidenceInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("project") is not None:
        out["project"] = data["project"]
    else:
        out["project"] = ""
    if data.get("filters") is not None:
        import capo_assurance.types.evidence_filter_list

        out["filters"] = capo_assurance.types.evidence_filter_list.deserialize_cbor(
            data["filters"]
        )
    return out

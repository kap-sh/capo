"""Generated from Smithy shape ``com.amazonaws.assurance#ListControlResourcesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_assurance.types.control_id
    import capo_assurance.types.environment_arn
    import capo_assurance.types.framework_name
    import capo_assurance.types.framework_version
    import capo_assurance.types.max_results
    import capo_assurance.types.pagination_token
    import capo_assurance.types.project_name


class ListControlResourcesInput(TypedDict, closed=True):
    environment_arn: "capo_assurance.types.environment_arn.EnvironmentArn"
    """<p>The Amazon Resource Name (ARN) of this governance environment.</p>"""
    framework: "capo_assurance.types.framework_name.FrameworkName"
    """<p>The name of the compliance framework.</p>"""
    framework_version: "capo_assurance.types.framework_version.FrameworkVersion"
    """<p>The version of the compliance framework.</p>"""
    control_id: "capo_assurance.types.control_id.ControlID"
    """<p>The identifier of the control.</p>"""
    project: NotRequired["capo_assurance.types.project_name.ProjectName"]
    """<p>Optional project scope. When provided, only resources that match the project's resource filters are considered. When omitted, all of the environment's resources are considered.</p>"""
    max_results: NotRequired["capo_assurance.types.max_results.MaxResults"]
    """<p>The maximum number of results to return on one page. The default is 50. If more results are available, use the <code>nextToken</code> value from the response to get the next page.</p>"""
    next_token: NotRequired["capo_assurance.types.pagination_token.PaginationToken"]
    """<p>The pagination token returned by a previous request. Use it to retrieve the next page of results.</p>"""


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListControlResourcesInput) -> dict:
    out: dict = {}
    out["environmentArn"] = value["environment_arn"]
    out["framework"] = value["framework"]
    out["frameworkVersion"] = value["framework_version"]
    out["controlId"] = value["control_id"]
    if "project" in value:
        out["project"] = value["project"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListControlResourcesInput:
    out: ListControlResourcesInput = {}  # type: ignore[typeddict-item]
    if data.get("environmentArn") is not None:
        out["environment_arn"] = data["environmentArn"]
    else:
        out["environment_arn"] = ""
    if data.get("framework") is not None:
        out["framework"] = data["framework"]
    else:
        out["framework"] = ""
    if data.get("frameworkVersion") is not None:
        out["framework_version"] = data["frameworkVersion"]
    else:
        out["framework_version"] = ""
    if data.get("controlId") is not None:
        out["control_id"] = data["controlId"]
    else:
        out["control_id"] = ""
    if data.get("project") is not None:
        out["project"] = data["project"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

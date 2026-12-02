"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListProjectsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.project_entity_name
    import capo_sagemaker.types.project_sort_by
    import capo_sagemaker.types.project_sort_order
    import capo_sagemaker.types.project_type
    import capo_sagemaker.types.timestamp


class ListProjectsInput(TypedDict, closed=True):
    creation_time_after: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns the projects that were created after a specified time.</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>A filter that returns the projects that were created before a specified time.</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of projects to return in the response.</p>"""
    name_contains: NotRequired[
        "capo_sagemaker.types.project_entity_name.ProjectEntityName"
    ]
    """<p>A filter that returns the projects whose name contains a specified string.</p>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the result of the previous <code>ListProjects</code> request was truncated, the response includes a <code>NextToken</code>. To retrieve the next set of projects, use the token in the next request.</p>"""
    sort_by: NotRequired["capo_sagemaker.types.project_sort_by.ProjectSortBy"]
    """<p>The field by which to sort results. The default is <code>CreationTime</code>.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.project_sort_order.ProjectSortOrder"]
    """<p>The sort order for results. The default is <code>Ascending</code>.</p>"""
    project_type: NotRequired["capo_sagemaker.types.project_type.ProjectType"]
    """<p>A filter that returns only projects of the specified type. A <code>CLASSIC</code> filter also returns projects that have no project type.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListProjectsInput) -> dict:
    out: dict = {}
    if "creation_time_after" in value:
        import capo_sagemaker.types.timestamp

        out["CreationTimeAfter"] = (
            capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
                value["creation_time_after"]
            )
        )
    if "creation_time_before" in value:
        import capo_sagemaker.types.timestamp

        out["CreationTimeBefore"] = (
            capo_sagemaker.types.timestamp.serialize_aws_json_1_1(
                value["creation_time_before"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "name_contains" in value:
        out["NameContains"] = value["name_contains"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "sort_by" in value:
        import capo_sagemaker.types.project_sort_by

        out["SortBy"] = capo_sagemaker.types.project_sort_by.serialize_aws_json_1_1(
            value["sort_by"]
        )
    if "sort_order" in value:
        import capo_sagemaker.types.project_sort_order

        out["SortOrder"] = (
            capo_sagemaker.types.project_sort_order.serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    if "project_type" in value:
        import capo_sagemaker.types.project_type

        out["ProjectType"] = capo_sagemaker.types.project_type.serialize_aws_json_1_1(
            value["project_type"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> ListProjectsInput:
    out: ListProjectsInput = {}  # type: ignore[typeddict-item]
    if data.get("CreationTimeAfter") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time_after"] = (
            capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
                data["CreationTimeAfter"]
            )
        )
    if data.get("CreationTimeBefore") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time_before"] = (
            capo_sagemaker.types.timestamp.deserialize_aws_json_1_1(
                data["CreationTimeBefore"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NameContains") is not None:
        out["name_contains"] = data["NameContains"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("SortBy") is not None:
        import capo_sagemaker.types.project_sort_by

        out["sort_by"] = capo_sagemaker.types.project_sort_by.deserialize_aws_json_1_1(
            data["SortBy"]
        )
    if data.get("SortOrder") is not None:
        import capo_sagemaker.types.project_sort_order

        out["sort_order"] = (
            capo_sagemaker.types.project_sort_order.deserialize_aws_json_1_1(
                data["SortOrder"]
            )
        )
    if data.get("ProjectType") is not None:
        import capo_sagemaker.types.project_type

        out["project_type"] = (
            capo_sagemaker.types.project_type.deserialize_aws_json_1_1(
                data["ProjectType"]
            )
        )
    return out

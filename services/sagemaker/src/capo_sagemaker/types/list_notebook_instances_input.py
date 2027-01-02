"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListNotebookInstancesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.code_repository_contains
    import capo_sagemaker.types.code_repository_name_or_url
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.last_modified_time
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.notebook_instance_lifecycle_config_name
    import capo_sagemaker.types.notebook_instance_name_contains
    import capo_sagemaker.types.notebook_instance_sort_key
    import capo_sagemaker.types.notebook_instance_sort_order
    import capo_sagemaker.types.notebook_instance_status


class ListNotebookInstancesInput(TypedDict, closed=True):
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p> If the previous call to the <code>ListNotebookInstances</code> is truncated, the response includes a <code>NextToken</code>. You can use this token in your subsequent <code>ListNotebookInstances</code> request to fetch the next set of notebook instances. </p> <note> <p>You might specify a filter or a sort order in your request. When response is truncated, you must use the same values for the filer and sort order in the next request. </p> </note>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of notebook instances to return.</p>"""
    sort_by: NotRequired[
        "capo_sagemaker.types.notebook_instance_sort_key.NotebookInstanceSortKey"
    ]
    """<p>The field to sort results by. The default is <code>Name</code>.</p>"""
    sort_order: NotRequired[
        "capo_sagemaker.types.notebook_instance_sort_order.NotebookInstanceSortOrder"
    ]
    """<p>The sort order for results. </p>"""
    name_contains: NotRequired[
        "capo_sagemaker.types.notebook_instance_name_contains.NotebookInstanceNameContains"
    ]
    """<p>A string in the notebook instances' name. This filter returns only notebook instances whose name contains the specified string.</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>A filter that returns only notebook instances that were created before the specified time (timestamp). </p>"""
    creation_time_after: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>A filter that returns only notebook instances that were created after the specified time (timestamp).</p>"""
    last_modified_time_before: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>A filter that returns only notebook instances that were modified before the specified time (timestamp).</p>"""
    last_modified_time_after: NotRequired[
        "capo_sagemaker.types.last_modified_time.LastModifiedTime"
    ]
    """<p>A filter that returns only notebook instances that were modified after the specified time (timestamp).</p>"""
    status_equals: NotRequired[
        "capo_sagemaker.types.notebook_instance_status.NotebookInstanceStatus"
    ]
    """<p>A filter that returns only notebook instances with the specified status.</p>"""
    notebook_instance_lifecycle_config_name_contains: NotRequired[
        "capo_sagemaker.types.notebook_instance_lifecycle_config_name.NotebookInstanceLifecycleConfigName"
    ]
    """<p>A string in the name of a notebook instances lifecycle configuration associated with this notebook instance. This filter returns only notebook instances associated with a lifecycle configuration with a name that contains the specified string.</p>"""
    default_code_repository_contains: NotRequired[
        "capo_sagemaker.types.code_repository_contains.CodeRepositoryContains"
    ]
    """<p>A string in the name or URL of a Git repository associated with this notebook instance. This filter returns only notebook instances associated with a git repository with a name that contains the specified string.</p>"""
    additional_code_repository_equals: NotRequired[
        "capo_sagemaker.types.code_repository_name_or_url.CodeRepositoryNameOrUrl"
    ]
    """<p>A filter that returns only notebook instances with associated with the specified git repository.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListNotebookInstancesInput) -> dict:
    out: dict = {}
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "sort_by" in value:
        import capo_sagemaker.types.notebook_instance_sort_key

        out["SortBy"] = (
            capo_sagemaker.types.notebook_instance_sort_key._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_sagemaker.types.notebook_instance_sort_order

        out["SortOrder"] = (
            capo_sagemaker.types.notebook_instance_sort_order._serialize_aws_json_1_1(
                value["sort_order"]
            )
        )
    if "name_contains" in value:
        out["NameContains"] = value["name_contains"]
    if "creation_time_before" in value:
        import capo_sagemaker.types.creation_time

        out["CreationTimeBefore"] = (
            capo_sagemaker.types.creation_time._serialize_aws_json_1_1(
                value["creation_time_before"]
            )
        )
    if "creation_time_after" in value:
        import capo_sagemaker.types.creation_time

        out["CreationTimeAfter"] = (
            capo_sagemaker.types.creation_time._serialize_aws_json_1_1(
                value["creation_time_after"]
            )
        )
    if "last_modified_time_before" in value:
        import capo_sagemaker.types.last_modified_time

        out["LastModifiedTimeBefore"] = (
            capo_sagemaker.types.last_modified_time._serialize_aws_json_1_1(
                value["last_modified_time_before"]
            )
        )
    if "last_modified_time_after" in value:
        import capo_sagemaker.types.last_modified_time

        out["LastModifiedTimeAfter"] = (
            capo_sagemaker.types.last_modified_time._serialize_aws_json_1_1(
                value["last_modified_time_after"]
            )
        )
    if "status_equals" in value:
        import capo_sagemaker.types.notebook_instance_status

        out["StatusEquals"] = (
            capo_sagemaker.types.notebook_instance_status._serialize_aws_json_1_1(
                value["status_equals"]
            )
        )
    if "notebook_instance_lifecycle_config_name_contains" in value:
        out["NotebookInstanceLifecycleConfigNameContains"] = value[
            "notebook_instance_lifecycle_config_name_contains"
        ]
    if "default_code_repository_contains" in value:
        out["DefaultCodeRepositoryContains"] = value["default_code_repository_contains"]
    if "additional_code_repository_equals" in value:
        out["AdditionalCodeRepositoryEquals"] = value[
            "additional_code_repository_equals"
        ]
    return out

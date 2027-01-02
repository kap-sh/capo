"""Generated from Smithy shape ``com.amazonaws.sagemaker#ListModelPackagesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.arn_or_name
    import capo_sagemaker.types.creation_time
    import capo_sagemaker.types.max_results
    import capo_sagemaker.types.model_approval_status
    import capo_sagemaker.types.model_package_sort_by
    import capo_sagemaker.types.model_package_type
    import capo_sagemaker.types.name_contains
    import capo_sagemaker.types.next_token
    import capo_sagemaker.types.sort_order


class ListModelPackagesInput(TypedDict, closed=True):
    creation_time_after: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>A filter that returns only model packages created after the specified time (timestamp).</p>"""
    creation_time_before: NotRequired["capo_sagemaker.types.creation_time.CreationTime"]
    """<p>A filter that returns only model packages created before the specified time (timestamp).</p>"""
    max_results: NotRequired["capo_sagemaker.types.max_results.MaxResults"]
    """<p>The maximum number of model packages to return in the response.</p>"""
    name_contains: NotRequired["capo_sagemaker.types.name_contains.NameContains"]
    """<p>A string in the model package name. This filter returns only model packages whose name contains the specified string.</p>"""
    model_approval_status: NotRequired[
        "capo_sagemaker.types.model_approval_status.ModelApprovalStatus"
    ]
    """<p>A filter that returns only the model packages with the specified approval status.</p>"""
    model_package_group_name: NotRequired["capo_sagemaker.types.arn_or_name.ArnOrName"]
    """<p>A filter that returns only model versions that belong to the specified model group.</p>"""
    model_package_type: NotRequired[
        "capo_sagemaker.types.model_package_type.ModelPackageType"
    ]
    """<p>A filter that returns only the model packages of the specified type. This can be one of the following values.</p> <ul> <li> <p> <code>UNVERSIONED</code> - List only unversioined models. This is the default value if no <code>ModelPackageType</code> is specified.</p> </li> <li> <p> <code>VERSIONED</code> - List only versioned models.</p> </li> <li> <p> <code>BOTH</code> - List both versioned and unversioned models.</p> </li> </ul>"""
    next_token: NotRequired["capo_sagemaker.types.next_token.NextToken"]
    """<p>If the response to a previous <code>ListModelPackages</code> request was truncated, the response includes a <code>NextToken</code>. To retrieve the next set of model packages, use the token in the next request.</p>"""
    sort_by: NotRequired[
        "capo_sagemaker.types.model_package_sort_by.ModelPackageSortBy"
    ]
    """<p>The parameter by which to sort the results. The default is <code>CreationTime</code>.</p>"""
    sort_order: NotRequired["capo_sagemaker.types.sort_order.SortOrder"]
    """<p>The sort order for the results. The default is <code>Ascending</code>.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ListModelPackagesInput) -> dict:
    out: dict = {}
    if "creation_time_after" in value:
        import capo_sagemaker.types.creation_time

        out["CreationTimeAfter"] = (
            capo_sagemaker.types.creation_time._serialize_aws_json_1_1(
                value["creation_time_after"]
            )
        )
    if "creation_time_before" in value:
        import capo_sagemaker.types.creation_time

        out["CreationTimeBefore"] = (
            capo_sagemaker.types.creation_time._serialize_aws_json_1_1(
                value["creation_time_before"]
            )
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "name_contains" in value:
        out["NameContains"] = value["name_contains"]
    if "model_approval_status" in value:
        import capo_sagemaker.types.model_approval_status

        out["ModelApprovalStatus"] = (
            capo_sagemaker.types.model_approval_status._serialize_aws_json_1_1(
                value["model_approval_status"]
            )
        )
    if "model_package_group_name" in value:
        out["ModelPackageGroupName"] = value["model_package_group_name"]
    if "model_package_type" in value:
        import capo_sagemaker.types.model_package_type

        out["ModelPackageType"] = (
            capo_sagemaker.types.model_package_type._serialize_aws_json_1_1(
                value["model_package_type"]
            )
        )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    if "sort_by" in value:
        import capo_sagemaker.types.model_package_sort_by

        out["SortBy"] = (
            capo_sagemaker.types.model_package_sort_by._serialize_aws_json_1_1(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_sagemaker.types.sort_order

        out["SortOrder"] = capo_sagemaker.types.sort_order._serialize_aws_json_1_1(
            value["sort_order"]
        )
    return out

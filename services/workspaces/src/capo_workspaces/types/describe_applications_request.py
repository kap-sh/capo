"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeApplicationsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.compute_list
    import capo_workspaces.types.limit
    import capo_workspaces.types.operating_system_name_list
    import capo_workspaces.types.pagination_token
    import capo_workspaces.types.work_space_application_id_list
    import capo_workspaces.types.work_space_application_license_type
    import capo_workspaces.types.work_space_application_owner


class DescribeApplicationsRequest(TypedDict, closed=True):
    application_ids: NotRequired[
        "capo_workspaces.types.work_space_application_id_list.WorkSpaceApplicationIdList"
    ]
    """<p>The identifiers of one or more applications.</p>"""
    compute_type_names: NotRequired["capo_workspaces.types.compute_list.ComputeList"]
    """<p>The compute types supported by the applications.</p>"""
    license_type: NotRequired[
        "capo_workspaces.types.work_space_application_license_type.WorkSpaceApplicationLicenseType"
    ]
    """<p>The license availability for the applications.</p>"""
    operating_system_names: NotRequired[
        "capo_workspaces.types.operating_system_name_list.OperatingSystemNameList"
    ]
    """<p>The operating systems supported by the applications.</p>"""
    owner: NotRequired[
        "capo_workspaces.types.work_space_application_owner.WorkSpaceApplicationOwner"
    ]
    """<p>The owner of the applications.</p>"""
    max_results: NotRequired["capo_workspaces.types.limit.Limit"]
    """<p>The maximum number of applications to return.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeApplicationsRequest) -> dict:
    out: dict = {}
    if "application_ids" in value:
        import capo_workspaces.types.work_space_application_id_list

        out["ApplicationIds"] = (
            capo_workspaces.types.work_space_application_id_list._serialize_aws_json_1_1(
                value["application_ids"]
            )
        )
    if "compute_type_names" in value:
        import capo_workspaces.types.compute_list

        out["ComputeTypeNames"] = (
            capo_workspaces.types.compute_list._serialize_aws_json_1_1(
                value["compute_type_names"]
            )
        )
    if "license_type" in value:
        import capo_workspaces.types.work_space_application_license_type

        out["LicenseType"] = (
            capo_workspaces.types.work_space_application_license_type._serialize_aws_json_1_1(
                value["license_type"]
            )
        )
    if "operating_system_names" in value:
        import capo_workspaces.types.operating_system_name_list

        out["OperatingSystemNames"] = (
            capo_workspaces.types.operating_system_name_list._serialize_aws_json_1_1(
                value["operating_system_names"]
            )
        )
    if "owner" in value:
        out["Owner"] = value["owner"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeApplicationsRequest) -> dict:
    out: dict = {}
    if "application_ids" in value:
        import capo_workspaces.types.work_space_application_id_list

        out["ApplicationIds"] = (
            capo_workspaces.types.work_space_application_id_list._serialize_cbor(
                value["application_ids"]
            )
        )
    if "compute_type_names" in value:
        import capo_workspaces.types.compute_list

        out["ComputeTypeNames"] = capo_workspaces.types.compute_list._serialize_cbor(
            value["compute_type_names"]
        )
    if "license_type" in value:
        import capo_workspaces.types.work_space_application_license_type

        out["LicenseType"] = (
            capo_workspaces.types.work_space_application_license_type._serialize_cbor(
                value["license_type"]
            )
        )
    if "operating_system_names" in value:
        import capo_workspaces.types.operating_system_name_list

        out["OperatingSystemNames"] = (
            capo_workspaces.types.operating_system_name_list._serialize_cbor(
                value["operating_system_names"]
            )
        )
    if "owner" in value:
        out["Owner"] = value["owner"]
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out

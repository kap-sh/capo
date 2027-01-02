"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeWorkspacesPoolsFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.describe_workspaces_pools_filter_name
    import capo_workspaces.types.describe_workspaces_pools_filter_operator
    import capo_workspaces.types.describe_workspaces_pools_filter_values


class DescribeWorkspacesPoolsFilter(TypedDict, closed=True):
    name: "capo_workspaces.types.describe_workspaces_pools_filter_name.DescribeWorkspacesPoolsFilterName"
    """<p>The name of the pool to filter.</p>"""
    values: "capo_workspaces.types.describe_workspaces_pools_filter_values.DescribeWorkspacesPoolsFilterValues"
    """<p>The values for filtering WorkSpaces Pools.</p>"""
    operator: "capo_workspaces.types.describe_workspaces_pools_filter_operator.DescribeWorkspacesPoolsFilterOperator"
    """<p>The operator values for filtering WorkSpaces Pools.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeWorkspacesPoolsFilter) -> dict:
    out: dict = {}
    import capo_workspaces.types.describe_workspaces_pools_filter_name

    out["Name"] = (
        capo_workspaces.types.describe_workspaces_pools_filter_name._serialize_aws_json_1_1(
            value["name"]
        )
    )
    import capo_workspaces.types.describe_workspaces_pools_filter_values

    out["Values"] = (
        capo_workspaces.types.describe_workspaces_pools_filter_values._serialize_aws_json_1_1(
            value["values"]
        )
    )
    import capo_workspaces.types.describe_workspaces_pools_filter_operator

    out["Operator"] = (
        capo_workspaces.types.describe_workspaces_pools_filter_operator._serialize_aws_json_1_1(
            value["operator"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeWorkspacesPoolsFilter) -> dict:
    out: dict = {}
    import capo_workspaces.types.describe_workspaces_pools_filter_name

    out["Name"] = (
        capo_workspaces.types.describe_workspaces_pools_filter_name._serialize_cbor(
            value["name"]
        )
    )
    import capo_workspaces.types.describe_workspaces_pools_filter_values

    out["Values"] = (
        capo_workspaces.types.describe_workspaces_pools_filter_values._serialize_cbor(
            value["values"]
        )
    )
    import capo_workspaces.types.describe_workspaces_pools_filter_operator

    out["Operator"] = (
        capo_workspaces.types.describe_workspaces_pools_filter_operator._serialize_cbor(
            value["operator"]
        )
    )
    return out

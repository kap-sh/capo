"""Generated from Smithy shape ``com.amazonaws.workspaces#DescribeApplicationAssociationsResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.application_resource_association_list
    import capo_workspaces.types.pagination_token


class DescribeApplicationAssociationsResult(TypedDict, closed=True):
    associations: NotRequired[
        "capo_workspaces.types.application_resource_association_list.ApplicationResourceAssociationList"
    ]
    """<p>List of associations and information about them.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeApplicationAssociationsResult:
    out: DescribeApplicationAssociationsResult = {}  # type: ignore[typeddict-item]
    if data.get("Associations") is not None:
        import capo_workspaces.types.application_resource_association_list

        out["associations"] = (
            capo_workspaces.types.application_resource_association_list._deserialize_aws_json_1_1(
                data["Associations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> DescribeApplicationAssociationsResult:
    out: DescribeApplicationAssociationsResult = {}  # type: ignore[typeddict-item]
    if data.get("Associations") is not None:
        import capo_workspaces.types.application_resource_association_list

        out["associations"] = (
            capo_workspaces.types.application_resource_association_list._deserialize_cbor(
                data["Associations"]
            )
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

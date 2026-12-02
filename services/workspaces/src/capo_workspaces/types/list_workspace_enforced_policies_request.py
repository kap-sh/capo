"""Generated from Smithy shape ``com.amazonaws.workspaces#ListWorkspaceEnforcedPoliciesRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces.types.limit100
    import capo_workspaces.types.pagination_token
    import capo_workspaces.types.resource_owner_type


class ListWorkspaceEnforcedPoliciesRequest(TypedDict, closed=True):
    owner: NotRequired["capo_workspaces.types.resource_owner_type.ResourceOwnerType"]
    """<p>If you specify this field, the operation returns only policies with this owner: <code>SELF</code> or <code>AMAZON</code>. Omit it to return both.</p>"""
    max_results: NotRequired["capo_workspaces.types.limit100.Limit100"]
    """<p>The maximum number of items to return. Valid range: 1–100.</p>"""
    next_token: NotRequired["capo_workspaces.types.pagination_token.PaginationToken"]
    """<p>If you received a <code>NextToken</code> from a previous call that was paginated, provide this token to receive the next set of results.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListWorkspaceEnforcedPoliciesRequest) -> dict:
    out: dict = {}
    if "owner" in value:
        import capo_workspaces.types.resource_owner_type

        out["Owner"] = capo_workspaces.types.resource_owner_type.serialize_aws_json_1_1(
            value["owner"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_aws_json_1_1(data: dict) -> ListWorkspaceEnforcedPoliciesRequest:
    out: ListWorkspaceEnforcedPoliciesRequest = {}  # type: ignore[typeddict-item]
    if data.get("Owner") is not None:
        import capo_workspaces.types.resource_owner_type

        out["owner"] = (
            capo_workspaces.types.resource_owner_type.deserialize_aws_json_1_1(
                data["Owner"]
            )
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: ListWorkspaceEnforcedPoliciesRequest) -> dict:
    out: dict = {}
    if "owner" in value:
        import capo_workspaces.types.resource_owner_type

        out["Owner"] = capo_workspaces.types.resource_owner_type.serialize_cbor(
            value["owner"]
        )
    if "max_results" in value:
        out["MaxResults"] = value["max_results"]
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    return out


def deserialize_cbor(data: dict) -> ListWorkspaceEnforcedPoliciesRequest:
    out: ListWorkspaceEnforcedPoliciesRequest = {}  # type: ignore[typeddict-item]
    if data.get("Owner") is not None:
        import capo_workspaces.types.resource_owner_type

        out["owner"] = capo_workspaces.types.resource_owner_type.deserialize_cbor(
            data["Owner"]
        )
    if data.get("MaxResults") is not None:
        out["max_results"] = data["MaxResults"]
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    return out

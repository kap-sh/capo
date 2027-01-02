"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ListManagedWorkgroupsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.managed_workgroups
    import capo_redshift_serverless.types.pagination_token


class ListManagedWorkgroupsResponse(TypedDict, closed=True):
    next_token: NotRequired[
        "capo_redshift_serverless.types.pagination_token.PaginationToken"
    ]
    """<p>If nextToken is returned, there are more results available. The value of nextToken is a unique pagination token for each page. To retrieve the next page, make the call again using the returned token.</p>"""
    managed_workgroups: NotRequired[
        "capo_redshift_serverless.types.managed_workgroups.ManagedWorkgroups"
    ]
    """<p>The returned array of managed workgroups.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListManagedWorkgroupsResponse:
    out: ListManagedWorkgroupsResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("managedWorkgroups") is not None:
        import capo_redshift_serverless.types.managed_workgroups

        out["managed_workgroups"] = (
            capo_redshift_serverless.types.managed_workgroups._deserialize_aws_json_1_1(
                data["managedWorkgroups"]
            )
        )
    return out

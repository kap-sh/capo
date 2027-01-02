"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#ListTableRestoreStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.pagination_token
    import capo_redshift_serverless.types.table_restore_status_list


class ListTableRestoreStatusResponse(TypedDict, closed=True):
    next_token: NotRequired[
        "capo_redshift_serverless.types.pagination_token.PaginationToken"
    ]
    """<p>If your initial <code>ListTableRestoreStatus</code> operation returns a <code>nextToken</code>, you can include the returned <code>nextToken</code> in following <code>ListTableRestoreStatus</code> operations. This will returns results on the next page.</p>"""
    table_restore_statuses: NotRequired[
        "capo_redshift_serverless.types.table_restore_status_list.TableRestoreStatusList"
    ]
    """<p>The array of returned <code>TableRestoreStatus</code> objects.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ListTableRestoreStatusResponse:
    out: ListTableRestoreStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("tableRestoreStatuses") is not None:
        import capo_redshift_serverless.types.table_restore_status_list

        out["table_restore_statuses"] = (
            capo_redshift_serverless.types.table_restore_status_list._deserialize_aws_json_1_1(
                data["tableRestoreStatuses"]
            )
        )
    return out

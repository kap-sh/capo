"""Generated from Smithy shape ``com.amazonaws.redshiftserverless#GetTableRestoreStatusResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_redshift_serverless.types.table_restore_status


class GetTableRestoreStatusResponse(TypedDict, closed=True):
    table_restore_status: NotRequired[
        "capo_redshift_serverless.types.table_restore_status.TableRestoreStatus"
    ]
    """<p>The returned <code>TableRestoreStatus</code> object that contains information about the status of your <code>RestoreTableFromSnapshot</code> request.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetTableRestoreStatusResponse:
    out: GetTableRestoreStatusResponse = {}  # type: ignore[typeddict-item]
    if data.get("tableRestoreStatus") is not None:
        import capo_redshift_serverless.types.table_restore_status

        out["table_restore_status"] = (
            capo_redshift_serverless.types.table_restore_status._deserialize_aws_json_1_1(
                data["tableRestoreStatus"]
            )
        )
    return out

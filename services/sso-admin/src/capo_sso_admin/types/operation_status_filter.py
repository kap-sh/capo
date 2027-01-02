"""Generated from Smithy shape ``com.amazonaws.ssoadmin#OperationStatusFilter``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.status_values


class OperationStatusFilter(TypedDict, closed=True):
    status: NotRequired["capo_sso_admin.types.status_values.StatusValues"]
    """<p>Filters the list operations result based on the status attribute.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: OperationStatusFilter) -> dict:
    out: dict = {}
    if "status" in value:
        import capo_sso_admin.types.status_values

        out["Status"] = capo_sso_admin.types.status_values._serialize_aws_json_1_1(
            value["status"]
        )
    return out

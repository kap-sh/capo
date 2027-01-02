"""Generated from Smithy shape ``com.amazonaws.lakeformation#BatchRevokePermissionsResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_lakeformation.types.batch_permissions_failure_list


class BatchRevokePermissionsResponse(TypedDict, closed=True):
    failures: NotRequired[
        "capo_lakeformation.types.batch_permissions_failure_list.BatchPermissionsFailureList"
    ]
    """<p>A list of failures to revoke permissions to the resources.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> BatchRevokePermissionsResponse:
    out: BatchRevokePermissionsResponse = {}  # type: ignore[typeddict-item]
    if data.get("Failures") is not None:
        import capo_lakeformation.types.batch_permissions_failure_list

        out["failures"] = (
            capo_lakeformation.types.batch_permissions_failure_list._deserialize_json(
                data["Failures"]
            )
        )
    return out

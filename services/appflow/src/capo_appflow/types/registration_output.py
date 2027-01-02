"""Generated from Smithy shape ``com.amazonaws.appflow#RegistrationOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appflow.types.execution_status
    import capo_appflow.types.string


class RegistrationOutput(TypedDict, closed=True):
    message: NotRequired["capo_appflow.types.string.String"]
    """<p>Explains the status of the registration attempt from Amazon AppFlow. If the attempt fails, the message explains why.</p>"""
    result: NotRequired["capo_appflow.types.string.String"]
    """<p>Indicates the number of resources that Amazon AppFlow created or updated. Possible resources include metadata tables and data partitions.</p>"""
    status: NotRequired["capo_appflow.types.execution_status.ExecutionStatus"]
    """<p>Indicates the status of the registration attempt from Amazon AppFlow.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> RegistrationOutput:
    out: RegistrationOutput = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("result") is not None:
        out["result"] = data["result"]
    if data.get("status") is not None:
        import capo_appflow.types.execution_status

        out["status"] = capo_appflow.types.execution_status._deserialize_json(
            data["status"]
        )
    return out

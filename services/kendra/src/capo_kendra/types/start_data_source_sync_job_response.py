"""Generated from Smithy shape ``com.amazonaws.kendra#StartDataSourceSyncJobResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kendra.types.string


class StartDataSourceSyncJobResponse(TypedDict, closed=True):
    execution_id: NotRequired["capo_kendra.types.string.String"]
    """<p>Identifies a particular synchronization job.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> StartDataSourceSyncJobResponse:
    out: StartDataSourceSyncJobResponse = {}  # type: ignore[typeddict-item]
    if data.get("ExecutionId") is not None:
        out["execution_id"] = data["ExecutionId"]
    return out

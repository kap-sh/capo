"""Generated from Smithy shape ``com.amazonaws.ssoadmin#RemoveRegionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.region_status


class RemoveRegionResponse(TypedDict, closed=True):
    status: NotRequired["capo_sso_admin.types.region_status.RegionStatus"]
    """<p>The status of the Region after the remove operation. The status is REMOVING when the asynchronous workflow is in progress. The Region record is deleted when the workflow completes.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> RemoveRegionResponse:
    out: RemoveRegionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sso_admin.types.region_status

        out["status"] = capo_sso_admin.types.region_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    return out

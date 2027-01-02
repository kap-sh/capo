"""Generated from Smithy shape ``com.amazonaws.ssoadmin#AddRegionResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sso_admin.types.region_status


class AddRegionResponse(TypedDict, closed=True):
    status: NotRequired["capo_sso_admin.types.region_status.RegionStatus"]
    """<p>The status of the Region after the Add operation. The status is ADDING when the asynchronous workflow is in progress and changes to ACTIVE when complete.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AddRegionResponse:
    out: AddRegionResponse = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        import capo_sso_admin.types.region_status

        out["status"] = capo_sso_admin.types.region_status._deserialize_aws_json_1_1(
            data["Status"]
        )
    return out

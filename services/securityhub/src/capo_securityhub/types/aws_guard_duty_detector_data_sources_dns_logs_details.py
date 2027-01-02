"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsGuardDutyDetectorDataSourcesDnsLogsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsGuardDutyDetectorDataSourcesDnsLogsDetails(TypedDict, closed=True):
    status: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> Describes whether DNS logs is enabled as a data source for the detector. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsGuardDutyDetectorDataSourcesDnsLogsDetails) -> dict:
    out: dict = {}
    if "status" in value:
        out["Status"] = value["status"]
    return out


def _deserialize_json(data: dict) -> AwsGuardDutyDetectorDataSourcesDnsLogsDetails:
    out: AwsGuardDutyDetectorDataSourcesDnsLogsDetails = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out

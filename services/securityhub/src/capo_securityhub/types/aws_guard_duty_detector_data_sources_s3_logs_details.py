"""Generated from Smithy shape ``com.amazonaws.securityhub#AwsGuardDutyDetectorDataSourcesS3LogsDetails``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.non_empty_string


class AwsGuardDutyDetectorDataSourcesS3LogsDetails(TypedDict, closed=True):
    status: NotRequired["capo_securityhub.types.non_empty_string.NonEmptyString"]
    """<p> A value that describes whether S3 data event logs are automatically enabled for new members of an organization. </p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: AwsGuardDutyDetectorDataSourcesS3LogsDetails) -> dict:
    out: dict = {}
    if "status" in value:
        out["Status"] = value["status"]
    return out


def _deserialize_json(data: dict) -> AwsGuardDutyDetectorDataSourcesS3LogsDetails:
    out: AwsGuardDutyDetectorDataSourcesS3LogsDetails = {}  # type: ignore[typeddict-item]
    if data.get("Status") is not None:
        out["status"] = data["Status"]
    return out

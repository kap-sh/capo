"""Generated from Smithy shape ``com.amazonaws.quicksight#DescribeDlpSettingRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_quicksight.types.aws_account_id
    import capo_quicksight.types.dlp_setting_id


class DescribeDlpSettingRequest(TypedDict, closed=True):
    aws_account_id: "capo_quicksight.types.aws_account_id.AwsAccountId"
    """<p>The ID of the Amazon Web Services account that contains the DLP setting that you want to describe.</p>"""
    dlp_setting_id: "capo_quicksight.types.dlp_setting_id.DlpSettingId"
    """<p>The ID of the DLP setting that you want to describe.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: DescribeDlpSettingRequest) -> dict:
    out: dict = {}
    return out


def deserialize_json(data: dict) -> DescribeDlpSettingRequest:
    out: DescribeDlpSettingRequest = {}  # type: ignore[typeddict-item]
    if data.get("AwsAccountId") is not None:
        out["aws_account_id"] = data["AwsAccountId"]
    else:
        out["aws_account_id"] = ""
    if data.get("DlpSettingId") is not None:
        out["dlp_setting_id"] = data["DlpSettingId"]
    else:
        out["dlp_setting_id"] = ""
    return out

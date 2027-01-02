"""Generated from Smithy shape ``com.amazonaws.ecr#PutAccountSettingResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.account_setting_name
    import capo_ecr.types.account_setting_value


class PutAccountSettingResponse(TypedDict, closed=True):
    name: NotRequired["capo_ecr.types.account_setting_name.AccountSettingName"]
    """<p>Retrieves the name of the account setting.</p>"""
    value: NotRequired["capo_ecr.types.account_setting_value.AccountSettingValue"]
    """<p>Retrieves the value of the specified account setting.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> PutAccountSettingResponse:
    out: PutAccountSettingResponse = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    if data.get("value") is not None:
        out["value"] = data["value"]
    return out

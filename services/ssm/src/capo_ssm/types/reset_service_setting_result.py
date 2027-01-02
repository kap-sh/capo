"""Generated from Smithy shape ``com.amazonaws.ssm#ResetServiceSettingResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.service_setting


class ResetServiceSettingResult(TypedDict, closed=True):
    service_setting: NotRequired["capo_ssm.types.service_setting.ServiceSetting"]
    """<p>The current, effective service setting after calling the ResetServiceSetting API operation.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResetServiceSettingResult:
    out: ResetServiceSettingResult = {}  # type: ignore[typeddict-item]
    if data.get("ServiceSetting") is not None:
        import capo_ssm.types.service_setting

        out["service_setting"] = (
            capo_ssm.types.service_setting._deserialize_aws_json_1_1(
                data["ServiceSetting"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.ssm#GetServiceSettingResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.service_setting


class GetServiceSettingResult(TypedDict, closed=True):
    service_setting: NotRequired["capo_ssm.types.service_setting.ServiceSetting"]
    """<p>The query result of the current service setting.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetServiceSettingResult:
    out: GetServiceSettingResult = {}  # type: ignore[typeddict-item]
    if data.get("ServiceSetting") is not None:
        import capo_ssm.types.service_setting

        out["service_setting"] = (
            capo_ssm.types.service_setting._deserialize_aws_json_1_1(
                data["ServiceSetting"]
            )
        )
    return out

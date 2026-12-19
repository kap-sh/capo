"""Generated from Smithy shape ``com.amazonaws.coda#GetSettingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.settings_detail


class GetSettingsOutput(TypedDict, closed=True):
    settings: NotRequired["capo_coda.types.settings_detail.SettingsDetail"]
    """<p>The settings of the account. This member is present only when the account has settings.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetSettingsOutput) -> dict:
    out: dict = {}
    if "settings" in value:
        import capo_coda.types.settings_detail

        out["Settings"] = capo_coda.types.settings_detail.serialize_aws_json_1_0(
            value["settings"]
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> GetSettingsOutput:
    out: GetSettingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Settings") is not None:
        import capo_coda.types.settings_detail

        out["settings"] = capo_coda.types.settings_detail.deserialize_aws_json_1_0(
            data["Settings"]
        )
    return out

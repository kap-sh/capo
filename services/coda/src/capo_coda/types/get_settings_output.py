"""Generated from Smithy shape ``com.amazonaws.coda#GetSettingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_coda.types.settings_detail


class GetSettingsOutput(TypedDict, closed=True):
    settings: NotRequired["capo_coda.types.settings_detail.SettingsDetail"]
    """<p>The settings of the account. This member is present only when the account has settings.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> GetSettingsOutput:
    out: GetSettingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Settings") is not None:
        import capo_coda.types.settings_detail

        out["settings"] = capo_coda.types.settings_detail._deserialize_aws_json_1_0(
            data["Settings"]
        )
    return out

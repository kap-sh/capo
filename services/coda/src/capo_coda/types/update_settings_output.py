"""Generated from Smithy shape ``com.amazonaws.coda#UpdateSettingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_coda.errors import DeserializationError

if TYPE_CHECKING:
    import capo_coda.types.settings_detail


class UpdateSettingsOutput(TypedDict, closed=True):
    settings: "capo_coda.types.settings_detail.SettingsDetail"
    """<p>The updated settings.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> UpdateSettingsOutput:
    out: UpdateSettingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Settings") is not None:
        import capo_coda.types.settings_detail

        out["settings"] = capo_coda.types.settings_detail._deserialize_aws_json_1_0(
            data["Settings"]
        )
    else:
        raise DeserializationError("UpdateSettingsOutput.settings required")
    return out

"""Generated from Smithy shape ``com.amazonaws.odb#AutonomousDatabaseCharacterSetSummary``."""

from typing_extensions import NotRequired, TypedDict


class AutonomousDatabaseCharacterSetSummary(TypedDict, closed=True):
    character_set: NotRequired["str"]
    """<p>The name of the character set.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AutonomousDatabaseCharacterSetSummary:
    out: AutonomousDatabaseCharacterSetSummary = {}  # type: ignore[typeddict-item]
    if data.get("characterSet") is not None:
        out["character_set"] = data["characterSet"]
    return out

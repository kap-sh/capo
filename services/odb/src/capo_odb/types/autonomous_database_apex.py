"""Generated from Smithy shape ``com.amazonaws.odb#AutonomousDatabaseApex``."""

from typing_extensions import NotRequired, TypedDict


class AutonomousDatabaseApex(TypedDict, closed=True):
    apex_version: NotRequired["str"]
    """<p>The Oracle Application Express (APEX) version of the Autonomous Database.</p>"""
    ords_version: NotRequired["str"]
    """<p>The Oracle REST Data Services (ORDS) version of the Autonomous Database.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> AutonomousDatabaseApex:
    out: AutonomousDatabaseApex = {}  # type: ignore[typeddict-item]
    if data.get("apexVersion") is not None:
        out["apex_version"] = data["apexVersion"]
    if data.get("ordsVersion") is not None:
        out["ords_version"] = data["ordsVersion"]
    return out

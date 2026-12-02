"""Generated from Smithy shape ``com.amazonaws.acm#FindingCounts``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.finding_count


class FindingCounts(TypedDict, closed=True):
    critical: "capo_acm.types.finding_count.FindingCount"
    """Open findings of critical severity."""
    high: "capo_acm.types.finding_count.FindingCount"
    """Open findings of high severity."""
    medium: "capo_acm.types.finding_count.FindingCount"
    """Open findings of medium severity."""
    low: "capo_acm.types.finding_count.FindingCount"
    """Open findings of low severity."""
    informational: "capo_acm.types.finding_count.FindingCount"
    """Open findings of informational severity."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: FindingCounts) -> dict:
    out: dict = {}
    out["Critical"] = value["critical"]
    out["High"] = value["high"]
    out["Medium"] = value["medium"]
    out["Low"] = value["low"]
    out["Informational"] = value["informational"]
    return out


def deserialize_aws_json_1_1(data: dict) -> FindingCounts:
    out: FindingCounts = {}  # type: ignore[typeddict-item]
    if data.get("Critical") is not None:
        out["critical"] = data["Critical"]
    else:
        out["critical"] = 0
    if data.get("High") is not None:
        out["high"] = data["High"]
    else:
        out["high"] = 0
    if data.get("Medium") is not None:
        out["medium"] = data["Medium"]
    else:
        out["medium"] = 0
    if data.get("Low") is not None:
        out["low"] = data["Low"]
    else:
        out["low"] = 0
    if data.get("Informational") is not None:
        out["informational"] = data["Informational"]
    else:
        out["informational"] = 0
    return out

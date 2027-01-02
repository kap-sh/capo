"""Generated from Smithy shape ``com.amazonaws.securityhub#ResourceSeverityBreakdown``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_securityhub.types.integer


class ResourceSeverityBreakdown(TypedDict, closed=True):
    other: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of findings not in any of the severity categories.</p>"""
    fatal: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of findings with a severity level of fatal.</p>"""
    critical: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of findings with a severity level of critical.</p>"""
    high: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of findings with a severity level of high.</p>"""
    medium: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of findings with a severity level of medium.</p>"""
    low: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of findings with a severity level of low.</p>"""
    informational: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of findings that provide security-related information.</p>"""
    unknown: NotRequired["capo_securityhub.types.integer.Integer"]
    """<p>The number of findings with a severity level cannot be determined.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> ResourceSeverityBreakdown:
    out: ResourceSeverityBreakdown = {}  # type: ignore[typeddict-item]
    if data.get("Other") is not None:
        out["other"] = data["Other"]
    if data.get("Fatal") is not None:
        out["fatal"] = data["Fatal"]
    if data.get("Critical") is not None:
        out["critical"] = data["Critical"]
    if data.get("High") is not None:
        out["high"] = data["High"]
    if data.get("Medium") is not None:
        out["medium"] = data["Medium"]
    if data.get("Low") is not None:
        out["low"] = data["Low"]
    if data.get("Informational") is not None:
        out["informational"] = data["Informational"]
    if data.get("Unknown") is not None:
        out["unknown"] = data["Unknown"]
    return out

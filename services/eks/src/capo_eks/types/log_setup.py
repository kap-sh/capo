"""Generated from Smithy shape ``com.amazonaws.eks#LogSetup``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_eks.types.boxed_boolean
    import capo_eks.types.log_types


class LogSetup(TypedDict, closed=True):
    types: NotRequired["capo_eks.types.log_types.LogTypes"]
    """<p>The available cluster control plane log types.</p>"""
    enabled: NotRequired["capo_eks.types.boxed_boolean.BoxedBoolean"]
    """<p>If a log type is enabled, that log type exports its control plane logs to CloudWatch Logs . If a log type isn't enabled, that log type doesn't export its control plane logs. Each individual log type can be enabled or disabled independently.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: LogSetup) -> dict:
    out: dict = {}
    if "types" in value:
        import capo_eks.types.log_types

        out["types"] = capo_eks.types.log_types._serialize_json(value["types"])
    if "enabled" in value:
        out["enabled"] = value["enabled"]
    return out


def _deserialize_json(data: dict) -> LogSetup:
    out: LogSetup = {}  # type: ignore[typeddict-item]
    if data.get("types") is not None:
        import capo_eks.types.log_types

        out["types"] = capo_eks.types.log_types._deserialize_json(data["types"])
    if data.get("enabled") is not None:
        out["enabled"] = data["enabled"]
    return out

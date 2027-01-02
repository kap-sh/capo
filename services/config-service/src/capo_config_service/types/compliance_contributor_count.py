"""Generated from Smithy shape ``com.amazonaws.configservice#ComplianceContributorCount``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_config_service.types.boolean
    import capo_config_service.types.integer


class ComplianceContributorCount(TypedDict, closed=True):
    capped_count: "capo_config_service.types.integer.Integer"
    """<p>The number of Amazon Web Services resources or Config rules responsible for the current compliance of the item.</p>"""
    cap_exceeded: "capo_config_service.types.boolean.Boolean"
    """<p>Indicates whether the maximum count is reached.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ComplianceContributorCount:
    out: ComplianceContributorCount = {}  # type: ignore[typeddict-item]
    if data.get("CappedCount") is not None:
        out["capped_count"] = data["CappedCount"]
    else:
        out["capped_count"] = 0
    if data.get("CapExceeded") is not None:
        out["cap_exceeded"] = data["CapExceeded"]
    else:
        out["cap_exceeded"] = False
    return out

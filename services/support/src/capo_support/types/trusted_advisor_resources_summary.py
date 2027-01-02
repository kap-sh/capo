"""Generated from Smithy shape ``com.amazonaws.support#TrustedAdvisorResourcesSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_support.types.long


class TrustedAdvisorResourcesSummary(TypedDict, closed=True):
    resources_processed: "capo_support.types.long.Long"
    """<p>The number of Amazon Web Services resources that were analyzed by the Trusted Advisor check.</p>"""
    resources_flagged: "capo_support.types.long.Long"
    """<p>The number of Amazon Web Services resources that were flagged (listed) by the Trusted Advisor check.</p>"""
    resources_ignored: "capo_support.types.long.Long"
    """<p>The number of Amazon Web Services resources ignored by Trusted Advisor because information was unavailable.</p>"""
    resources_suppressed: "capo_support.types.long.Long"
    """<p>The number of Amazon Web Services resources ignored by Trusted Advisor because they were marked as suppressed by the user.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> TrustedAdvisorResourcesSummary:
    out: TrustedAdvisorResourcesSummary = {}  # type: ignore[typeddict-item]
    if data.get("resourcesProcessed") is not None:
        out["resources_processed"] = data["resourcesProcessed"]
    else:
        out["resources_processed"] = 0
    if data.get("resourcesFlagged") is not None:
        out["resources_flagged"] = data["resourcesFlagged"]
    else:
        out["resources_flagged"] = 0
    if data.get("resourcesIgnored") is not None:
        out["resources_ignored"] = data["resourcesIgnored"]
    else:
        out["resources_ignored"] = 0
    if data.get("resourcesSuppressed") is not None:
        out["resources_suppressed"] = data["resourcesSuppressed"]
    else:
        out["resources_suppressed"] = 0
    return out

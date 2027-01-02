"""Generated from Smithy shape ``com.amazonaws.ecr#Remediation``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ecr.types.recommendation


class Remediation(TypedDict, closed=True):
    recommendation: NotRequired["capo_ecr.types.recommendation.Recommendation"]
    """<p>An object that contains information about the recommended course of action to remediate the finding.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> Remediation:
    out: Remediation = {}  # type: ignore[typeddict-item]
    if data.get("recommendation") is not None:
        import capo_ecr.types.recommendation

        out["recommendation"] = capo_ecr.types.recommendation._deserialize_aws_json_1_1(
            data["recommendation"]
        )
    return out

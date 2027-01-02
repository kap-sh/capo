"""Generated from Smithy shape ``com.amazonaws.organizations#DescribeEffectivePolicyResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_organizations.types.effective_policy


class DescribeEffectivePolicyResponse(TypedDict, closed=True):
    effective_policy: NotRequired[
        "capo_organizations.types.effective_policy.EffectivePolicy"
    ]
    """<p>The contents of the effective policy.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeEffectivePolicyResponse:
    out: DescribeEffectivePolicyResponse = {}  # type: ignore[typeddict-item]
    if data.get("EffectivePolicy") is not None:
        import capo_organizations.types.effective_policy

        out["effective_policy"] = (
            capo_organizations.types.effective_policy._deserialize_aws_json_1_1(
                data["EffectivePolicy"]
            )
        )
    return out

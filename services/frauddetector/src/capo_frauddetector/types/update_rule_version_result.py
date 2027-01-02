"""Generated from Smithy shape ``com.amazonaws.frauddetector#UpdateRuleVersionResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_frauddetector.types.rule


class UpdateRuleVersionResult(TypedDict, closed=True):
    rule: NotRequired["capo_frauddetector.types.rule.Rule"]
    """<p>The new rule version that was created.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UpdateRuleVersionResult:
    out: UpdateRuleVersionResult = {}  # type: ignore[typeddict-item]
    if data.get("rule") is not None:
        import capo_frauddetector.types.rule

        out["rule"] = capo_frauddetector.types.rule._deserialize_aws_json_1_1(
            data["rule"]
        )
    return out

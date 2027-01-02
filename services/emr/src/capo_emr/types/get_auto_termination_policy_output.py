"""Generated from Smithy shape ``com.amazonaws.emr#GetAutoTerminationPolicyOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.auto_termination_policy


class GetAutoTerminationPolicyOutput(TypedDict, closed=True):
    auto_termination_policy: NotRequired[
        "capo_emr.types.auto_termination_policy.AutoTerminationPolicy"
    ]
    """<p>Specifies the auto-termination policy that is attached to an Amazon EMR cluster. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetAutoTerminationPolicyOutput:
    out: GetAutoTerminationPolicyOutput = {}  # type: ignore[typeddict-item]
    if data.get("AutoTerminationPolicy") is not None:
        import capo_emr.types.auto_termination_policy

        out["auto_termination_policy"] = (
            capo_emr.types.auto_termination_policy._deserialize_aws_json_1_1(
                data["AutoTerminationPolicy"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.emr#DescribeStepOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.step


class DescribeStepOutput(TypedDict, closed=True):
    step: NotRequired["capo_emr.types.step.Step"]
    """<p>The step details for the requested step identifier.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> DescribeStepOutput:
    out: DescribeStepOutput = {}  # type: ignore[typeddict-item]
    if data.get("Step") is not None:
        import capo_emr.types.step

        out["step"] = capo_emr.types.step._deserialize_aws_json_1_1(data["Step"])
    return out

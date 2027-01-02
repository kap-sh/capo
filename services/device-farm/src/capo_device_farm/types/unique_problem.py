"""Generated from Smithy shape ``com.amazonaws.devicefarm#UniqueProblem``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_device_farm.types.message
    import capo_device_farm.types.problems


class UniqueProblem(TypedDict, closed=True):
    message: NotRequired["capo_device_farm.types.message.Message"]
    """<p>A message about the unique problems' result.</p>"""
    problems: NotRequired["capo_device_farm.types.problems.Problems"]
    """<p>Information about the problems.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> UniqueProblem:
    out: UniqueProblem = {}  # type: ignore[typeddict-item]
    if data.get("message") is not None:
        out["message"] = data["message"]
    if data.get("problems") is not None:
        import capo_device_farm.types.problems

        out["problems"] = capo_device_farm.types.problems._deserialize_aws_json_1_1(
            data["problems"]
        )
    return out

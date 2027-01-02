"""Generated from Smithy shape ``com.amazonaws.emr#CancelStepsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_emr.types.cancel_steps_info_list


class CancelStepsOutput(TypedDict, closed=True):
    cancel_steps_info_list: NotRequired[
        "capo_emr.types.cancel_steps_info_list.CancelStepsInfoList"
    ]
    """<p>A list of <a>CancelStepsInfo</a>, which shows the status of specified cancel requests for each <code>StepID</code> specified.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> CancelStepsOutput:
    out: CancelStepsOutput = {}  # type: ignore[typeddict-item]
    if data.get("CancelStepsInfoList") is not None:
        import capo_emr.types.cancel_steps_info_list

        out["cancel_steps_info_list"] = (
            capo_emr.types.cancel_steps_info_list._deserialize_aws_json_1_1(
                data["CancelStepsInfoList"]
            )
        )
    return out

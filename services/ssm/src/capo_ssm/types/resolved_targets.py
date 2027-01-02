"""Generated from Smithy shape ``com.amazonaws.ssm#ResolvedTargets``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_ssm.types.boolean
    import capo_ssm.types.target_parameter_list


class ResolvedTargets(TypedDict, closed=True):
    parameter_values: NotRequired[
        "capo_ssm.types.target_parameter_list.TargetParameterList"
    ]
    """<p>A list of parameter values sent to targets that resolved during the Automation execution.</p>"""
    truncated: "capo_ssm.types.boolean.Boolean"
    """<p>A boolean value indicating whether the resolved target list is truncated.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ResolvedTargets:
    out: ResolvedTargets = {}  # type: ignore[typeddict-item]
    if data.get("ParameterValues") is not None:
        import capo_ssm.types.target_parameter_list

        out["parameter_values"] = (
            capo_ssm.types.target_parameter_list._deserialize_aws_json_1_1(
                data["ParameterValues"]
            )
        )
    if data.get("Truncated") is not None:
        out["truncated"] = data["Truncated"]
    else:
        out["truncated"] = False
    return out

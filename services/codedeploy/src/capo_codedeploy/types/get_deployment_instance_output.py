"""Generated from Smithy shape ``com.amazonaws.codedeploy#GetDeploymentInstanceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.instance_summary


class GetDeploymentInstanceOutput(TypedDict, closed=True):
    instance_summary: NotRequired[
        "capo_codedeploy.types.instance_summary.InstanceSummary"
    ]
    """<p> Information about the instance. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetDeploymentInstanceOutput:
    out: GetDeploymentInstanceOutput = {}  # type: ignore[typeddict-item]
    if data.get("instanceSummary") is not None:
        import capo_codedeploy.types.instance_summary

        out["instance_summary"] = (
            capo_codedeploy.types.instance_summary._deserialize_aws_json_1_1(
                data["instanceSummary"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetDeploymentInstanceOutput:
    out: GetDeploymentInstanceOutput = {}  # type: ignore[typeddict-item]
    if data.get("instanceSummary") is not None:
        import capo_codedeploy.types.instance_summary

        out["instance_summary"] = (
            capo_codedeploy.types.instance_summary._deserialize_cbor(
                data["instanceSummary"]
            )
        )
    return out

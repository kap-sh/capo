"""Generated from Smithy shape ``com.amazonaws.codedeploy#GetOnPremisesInstanceOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.instance_info


class GetOnPremisesInstanceOutput(TypedDict, closed=True):
    instance_info: NotRequired["capo_codedeploy.types.instance_info.InstanceInfo"]
    """<p> Information about the on-premises instance. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetOnPremisesInstanceOutput:
    out: GetOnPremisesInstanceOutput = {}  # type: ignore[typeddict-item]
    if data.get("instanceInfo") is not None:
        import capo_codedeploy.types.instance_info

        out["instance_info"] = (
            capo_codedeploy.types.instance_info._deserialize_aws_json_1_1(
                data["instanceInfo"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetOnPremisesInstanceOutput:
    out: GetOnPremisesInstanceOutput = {}  # type: ignore[typeddict-item]
    if data.get("instanceInfo") is not None:
        import capo_codedeploy.types.instance_info

        out["instance_info"] = capo_codedeploy.types.instance_info._deserialize_cbor(
            data["instanceInfo"]
        )
    return out

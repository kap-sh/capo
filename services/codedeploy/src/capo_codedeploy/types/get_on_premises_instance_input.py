"""Generated from Smithy shape ``com.amazonaws.codedeploy#GetOnPremisesInstanceInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.instance_name


class GetOnPremisesInstanceInput(TypedDict, closed=True):
    instance_name: "capo_codedeploy.types.instance_name.InstanceName"
    """<p> The name of the on-premises instance about which to get information. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: GetOnPremisesInstanceInput) -> dict:
    out: dict = {}
    out["instanceName"] = value["instance_name"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: GetOnPremisesInstanceInput) -> dict:
    out: dict = {}
    out["instanceName"] = value["instance_name"]
    return out

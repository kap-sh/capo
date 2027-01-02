"""Generated from Smithy shape ``com.amazonaws.codedeploy#BatchGetOnPremisesInstancesInput``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_codedeploy.types.instance_name_list


class BatchGetOnPremisesInstancesInput(TypedDict, closed=True):
    instance_names: "capo_codedeploy.types.instance_name_list.InstanceNameList"
    """<p>The names of the on-premises instances about which to get information. The maximum number of instance names you can specify is 25.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: BatchGetOnPremisesInstancesInput) -> dict:
    out: dict = {}
    import capo_codedeploy.types.instance_name_list

    out["instanceNames"] = (
        capo_codedeploy.types.instance_name_list._serialize_aws_json_1_1(
            value["instance_names"]
        )
    )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: BatchGetOnPremisesInstancesInput) -> dict:
    out: dict = {}
    import capo_codedeploy.types.instance_name_list

    out["instanceNames"] = capo_codedeploy.types.instance_name_list._serialize_cbor(
        value["instance_names"]
    )
    return out

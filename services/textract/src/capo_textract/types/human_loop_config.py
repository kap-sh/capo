"""Generated from Smithy shape ``com.amazonaws.textract#HumanLoopConfig``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_textract.types.flow_definition_arn
    import capo_textract.types.human_loop_data_attributes
    import capo_textract.types.human_loop_name


class HumanLoopConfig(TypedDict, closed=True):
    human_loop_name: "capo_textract.types.human_loop_name.HumanLoopName"
    """<p>The name of the human workflow used for this image. This should be kept unique within a region.</p>"""
    flow_definition_arn: "capo_textract.types.flow_definition_arn.FlowDefinitionArn"
    """<p>The Amazon Resource Name (ARN) of the flow definition.</p>"""
    data_attributes: NotRequired[
        "capo_textract.types.human_loop_data_attributes.HumanLoopDataAttributes"
    ]
    """<p>Sets attributes of the input data.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: HumanLoopConfig) -> dict:
    out: dict = {}
    out["HumanLoopName"] = value["human_loop_name"]
    out["FlowDefinitionArn"] = value["flow_definition_arn"]
    if "data_attributes" in value:
        import capo_textract.types.human_loop_data_attributes

        out["DataAttributes"] = (
            capo_textract.types.human_loop_data_attributes._serialize_aws_json_1_1(
                value["data_attributes"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: HumanLoopConfig) -> dict:
    out: dict = {}
    out["HumanLoopName"] = value["human_loop_name"]
    out["FlowDefinitionArn"] = value["flow_definition_arn"]
    if "data_attributes" in value:
        import capo_textract.types.human_loop_data_attributes

        out["DataAttributes"] = (
            capo_textract.types.human_loop_data_attributes._serialize_cbor(
                value["data_attributes"]
            )
        )
    return out

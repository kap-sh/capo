"""Generated from Smithy shape ``com.amazonaws.glue#AmazonRedshiftTarget``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.amazon_redshift_node_data
    import capo_glue.types.node_name
    import capo_glue.types.one_input


class AmazonRedshiftTarget(TypedDict, closed=True):
    name: NotRequired["capo_glue.types.node_name.NodeName"]
    """<p>The name of the Amazon Redshift target.</p>"""
    data: NotRequired[
        "capo_glue.types.amazon_redshift_node_data.AmazonRedshiftNodeData"
    ]
    """<p>Specifies the data of the Amazon Redshift target node.</p>"""
    inputs: NotRequired["capo_glue.types.one_input.OneInput"]
    """<p>The nodes that are inputs to the data target.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AmazonRedshiftTarget) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "data" in value:
        import capo_glue.types.amazon_redshift_node_data

        out["Data"] = capo_glue.types.amazon_redshift_node_data._serialize_aws_json_1_1(
            value["data"]
        )
    if "inputs" in value:
        import capo_glue.types.one_input

        out["Inputs"] = capo_glue.types.one_input._serialize_aws_json_1_1(
            value["inputs"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AmazonRedshiftTarget:
    out: AmazonRedshiftTarget = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Data") is not None:
        import capo_glue.types.amazon_redshift_node_data

        out["data"] = (
            capo_glue.types.amazon_redshift_node_data._deserialize_aws_json_1_1(
                data["Data"]
            )
        )
    if data.get("Inputs") is not None:
        import capo_glue.types.one_input

        out["inputs"] = capo_glue.types.one_input._deserialize_aws_json_1_1(
            data["Inputs"]
        )
    return out

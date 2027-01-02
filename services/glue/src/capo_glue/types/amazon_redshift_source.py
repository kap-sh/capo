"""Generated from Smithy shape ``com.amazonaws.glue#AmazonRedshiftSource``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_glue.types.amazon_redshift_node_data
    import capo_glue.types.node_name


class AmazonRedshiftSource(TypedDict, closed=True):
    name: NotRequired["capo_glue.types.node_name.NodeName"]
    """<p>The name of the Amazon Redshift source.</p>"""
    data: NotRequired[
        "capo_glue.types.amazon_redshift_node_data.AmazonRedshiftNodeData"
    ]
    """<p>Specifies the data of the Amazon Reshift source node.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: AmazonRedshiftSource) -> dict:
    out: dict = {}
    if "name" in value:
        out["Name"] = value["name"]
    if "data" in value:
        import capo_glue.types.amazon_redshift_node_data

        out["Data"] = capo_glue.types.amazon_redshift_node_data._serialize_aws_json_1_1(
            value["data"]
        )
    return out


def _deserialize_aws_json_1_1(data: dict) -> AmazonRedshiftSource:
    out: AmazonRedshiftSource = {}  # type: ignore[typeddict-item]
    if data.get("Name") is not None:
        out["name"] = data["Name"]
    if data.get("Data") is not None:
        import capo_glue.types.amazon_redshift_node_data

        out["data"] = (
            capo_glue.types.amazon_redshift_node_data._deserialize_aws_json_1_1(
                data["Data"]
            )
        )
    return out

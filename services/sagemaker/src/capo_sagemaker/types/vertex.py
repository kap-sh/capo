"""Generated from Smithy shape ``com.amazonaws.sagemaker#Vertex``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.association_entity_arn
    import capo_sagemaker.types.lineage_type
    import capo_sagemaker.types.string40
    import capo_sagemaker.types.vertex_source


class Vertex(TypedDict, closed=True):
    arn: NotRequired["capo_sagemaker.types.association_entity_arn.AssociationEntityArn"]
    """<p>The Amazon Resource Name (ARN) of the lineage entity resource.</p>"""
    type: NotRequired["capo_sagemaker.types.string40.String40"]
    """<p>The type of the lineage entity resource. For example: <code>DataSet</code>, <code>Model</code>, <code>Endpoint</code>, etc...</p>"""
    lineage_type: NotRequired["capo_sagemaker.types.lineage_type.LineageType"]
    """<p>The type of resource of the lineage entity.</p>"""
    source: NotRequired["capo_sagemaker.types.vertex_source.VertexSource"]
    """<p>The source of the lineage entity. <code>QueryLineage</code> returns this only when you set <code>IncludeSource</code> to <code>True</code>. <code>QueryLineage</code> doesn't return the source for a deleted entity or for an entity in another account.</p>"""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: Vertex) -> dict:
    out: dict = {}
    if "arn" in value:
        out["Arn"] = value["arn"]
    if "type" in value:
        out["Type"] = value["type"]
    if "lineage_type" in value:
        import capo_sagemaker.types.lineage_type

        out["LineageType"] = capo_sagemaker.types.lineage_type.serialize_aws_json_1_1(
            value["lineage_type"]
        )
    if "source" in value:
        import capo_sagemaker.types.vertex_source

        out["Source"] = capo_sagemaker.types.vertex_source.serialize_aws_json_1_1(
            value["source"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> Vertex:
    out: Vertex = {}  # type: ignore[typeddict-item]
    if data.get("Arn") is not None:
        out["arn"] = data["Arn"]
    if data.get("Type") is not None:
        out["type"] = data["Type"]
    if data.get("LineageType") is not None:
        import capo_sagemaker.types.lineage_type

        out["lineage_type"] = (
            capo_sagemaker.types.lineage_type.deserialize_aws_json_1_1(
                data["LineageType"]
            )
        )
    if data.get("Source") is not None:
        import capo_sagemaker.types.vertex_source

        out["source"] = capo_sagemaker.types.vertex_source.deserialize_aws_json_1_1(
            data["Source"]
        )
    return out

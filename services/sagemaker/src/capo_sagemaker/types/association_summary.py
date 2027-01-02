"""Generated from Smithy shape ``com.amazonaws.sagemaker#AssociationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_sagemaker.types.association_edge_type
    import capo_sagemaker.types.association_entity_arn
    import capo_sagemaker.types.experiment_entity_name
    import capo_sagemaker.types.string256
    import capo_sagemaker.types.timestamp
    import capo_sagemaker.types.user_context


class AssociationSummary(TypedDict, closed=True):
    source_arn: NotRequired[
        "capo_sagemaker.types.association_entity_arn.AssociationEntityArn"
    ]
    """<p>The ARN of the source.</p>"""
    destination_arn: NotRequired[
        "capo_sagemaker.types.association_entity_arn.AssociationEntityArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the destination.</p>"""
    source_type: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The source type.</p>"""
    destination_type: NotRequired["capo_sagemaker.types.string256.String256"]
    """<p>The destination type.</p>"""
    association_type: NotRequired[
        "capo_sagemaker.types.association_edge_type.AssociationEdgeType"
    ]
    """<p>The type of the association.</p>"""
    source_name: NotRequired[
        "capo_sagemaker.types.experiment_entity_name.ExperimentEntityName"
    ]
    """<p>The name of the source.</p>"""
    destination_name: NotRequired[
        "capo_sagemaker.types.experiment_entity_name.ExperimentEntityName"
    ]
    """<p>The name of the destination.</p>"""
    creation_time: NotRequired["capo_sagemaker.types.timestamp.Timestamp"]
    """<p>When the association was created.</p>"""
    created_by: NotRequired["capo_sagemaker.types.user_context.UserContext"]


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> AssociationSummary:
    out: AssociationSummary = {}  # type: ignore[typeddict-item]
    if data.get("SourceArn") is not None:
        out["source_arn"] = data["SourceArn"]
    if data.get("DestinationArn") is not None:
        out["destination_arn"] = data["DestinationArn"]
    if data.get("SourceType") is not None:
        out["source_type"] = data["SourceType"]
    if data.get("DestinationType") is not None:
        out["destination_type"] = data["DestinationType"]
    if data.get("AssociationType") is not None:
        import capo_sagemaker.types.association_edge_type

        out["association_type"] = (
            capo_sagemaker.types.association_edge_type._deserialize_aws_json_1_1(
                data["AssociationType"]
            )
        )
    if data.get("SourceName") is not None:
        out["source_name"] = data["SourceName"]
    if data.get("DestinationName") is not None:
        out["destination_name"] = data["DestinationName"]
    if data.get("CreationTime") is not None:
        import capo_sagemaker.types.timestamp

        out["creation_time"] = capo_sagemaker.types.timestamp._deserialize_aws_json_1_1(
            data["CreationTime"]
        )
    if data.get("CreatedBy") is not None:
        import capo_sagemaker.types.user_context

        out["created_by"] = capo_sagemaker.types.user_context._deserialize_aws_json_1_1(
            data["CreatedBy"]
        )
    return out

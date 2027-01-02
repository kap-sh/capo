"""Generated from Smithy shape ``com.amazonaws.bedrockagent#FlowValidationDetails``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agent.errors import DeserializationError
from capo_bedrock_agent.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agent.types.cyclic_connection_flow_validation_details
    import capo_bedrock_agent.types.duplicate_condition_expression_flow_validation_details
    import capo_bedrock_agent.types.duplicate_connections_flow_validation_details
    import capo_bedrock_agent.types.incompatible_connection_data_type_flow_validation_details
    import capo_bedrock_agent.types.invalid_loop_boundary_flow_validation_details
    import capo_bedrock_agent.types.loop_incompatible_node_type_flow_validation_details
    import capo_bedrock_agent.types.malformed_condition_expression_flow_validation_details
    import capo_bedrock_agent.types.malformed_node_input_expression_flow_validation_details
    import capo_bedrock_agent.types.mismatched_node_input_type_flow_validation_details
    import capo_bedrock_agent.types.mismatched_node_output_type_flow_validation_details
    import capo_bedrock_agent.types.missing_connection_configuration_flow_validation_details
    import capo_bedrock_agent.types.missing_default_condition_flow_validation_details
    import capo_bedrock_agent.types.missing_ending_nodes_flow_validation_details
    import capo_bedrock_agent.types.missing_loop_controller_node_flow_validation_details
    import capo_bedrock_agent.types.missing_loop_input_node_flow_validation_details
    import capo_bedrock_agent.types.missing_node_configuration_flow_validation_details
    import capo_bedrock_agent.types.missing_node_input_flow_validation_details
    import capo_bedrock_agent.types.missing_node_output_flow_validation_details
    import capo_bedrock_agent.types.missing_starting_nodes_flow_validation_details
    import capo_bedrock_agent.types.multiple_loop_controller_nodes_flow_validation_details
    import capo_bedrock_agent.types.multiple_loop_input_nodes_flow_validation_details
    import capo_bedrock_agent.types.multiple_node_input_connections_flow_validation_details
    import capo_bedrock_agent.types.unfulfilled_node_input_flow_validation_details
    import capo_bedrock_agent.types.unknown_connection_condition_flow_validation_details
    import capo_bedrock_agent.types.unknown_connection_source_flow_validation_details
    import capo_bedrock_agent.types.unknown_connection_source_output_flow_validation_details
    import capo_bedrock_agent.types.unknown_connection_target_flow_validation_details
    import capo_bedrock_agent.types.unknown_connection_target_input_flow_validation_details
    import capo_bedrock_agent.types.unknown_node_input_flow_validation_details
    import capo_bedrock_agent.types.unknown_node_output_flow_validation_details
    import capo_bedrock_agent.types.unreachable_node_flow_validation_details
    import capo_bedrock_agent.types.unsatisfied_connection_conditions_flow_validation_details
    import capo_bedrock_agent.types.unspecified_flow_validation_details


class FlowValidationDetailsCyclicConnectionMember(TypedDict, closed=True):
    cyclicConnection: "capo_bedrock_agent.types.cyclic_connection_flow_validation_details.CyclicConnectionFlowValidationDetails"


class FlowValidationDetailsDuplicateConnectionsMember(TypedDict, closed=True):
    duplicateConnections: "capo_bedrock_agent.types.duplicate_connections_flow_validation_details.DuplicateConnectionsFlowValidationDetails"


class FlowValidationDetailsDuplicateConditionExpressionMember(TypedDict, closed=True):
    duplicateConditionExpression: "capo_bedrock_agent.types.duplicate_condition_expression_flow_validation_details.DuplicateConditionExpressionFlowValidationDetails"


class FlowValidationDetailsUnreachableNodeMember(TypedDict, closed=True):
    unreachableNode: "capo_bedrock_agent.types.unreachable_node_flow_validation_details.UnreachableNodeFlowValidationDetails"


class FlowValidationDetailsUnknownConnectionSourceMember(TypedDict, closed=True):
    unknownConnectionSource: "capo_bedrock_agent.types.unknown_connection_source_flow_validation_details.UnknownConnectionSourceFlowValidationDetails"


class FlowValidationDetailsUnknownConnectionSourceOutputMember(TypedDict, closed=True):
    unknownConnectionSourceOutput: "capo_bedrock_agent.types.unknown_connection_source_output_flow_validation_details.UnknownConnectionSourceOutputFlowValidationDetails"


class FlowValidationDetailsUnknownConnectionTargetMember(TypedDict, closed=True):
    unknownConnectionTarget: "capo_bedrock_agent.types.unknown_connection_target_flow_validation_details.UnknownConnectionTargetFlowValidationDetails"


class FlowValidationDetailsUnknownConnectionTargetInputMember(TypedDict, closed=True):
    unknownConnectionTargetInput: "capo_bedrock_agent.types.unknown_connection_target_input_flow_validation_details.UnknownConnectionTargetInputFlowValidationDetails"


class FlowValidationDetailsUnknownConnectionConditionMember(TypedDict, closed=True):
    unknownConnectionCondition: "capo_bedrock_agent.types.unknown_connection_condition_flow_validation_details.UnknownConnectionConditionFlowValidationDetails"


class FlowValidationDetailsMalformedConditionExpressionMember(TypedDict, closed=True):
    malformedConditionExpression: "capo_bedrock_agent.types.malformed_condition_expression_flow_validation_details.MalformedConditionExpressionFlowValidationDetails"


class FlowValidationDetailsMalformedNodeInputExpressionMember(TypedDict, closed=True):
    malformedNodeInputExpression: "capo_bedrock_agent.types.malformed_node_input_expression_flow_validation_details.MalformedNodeInputExpressionFlowValidationDetails"


class FlowValidationDetailsMismatchedNodeInputTypeMember(TypedDict, closed=True):
    mismatchedNodeInputType: "capo_bedrock_agent.types.mismatched_node_input_type_flow_validation_details.MismatchedNodeInputTypeFlowValidationDetails"


class FlowValidationDetailsMismatchedNodeOutputTypeMember(TypedDict, closed=True):
    mismatchedNodeOutputType: "capo_bedrock_agent.types.mismatched_node_output_type_flow_validation_details.MismatchedNodeOutputTypeFlowValidationDetails"


class FlowValidationDetailsIncompatibleConnectionDataTypeMember(TypedDict, closed=True):
    incompatibleConnectionDataType: "capo_bedrock_agent.types.incompatible_connection_data_type_flow_validation_details.IncompatibleConnectionDataTypeFlowValidationDetails"


class FlowValidationDetailsMissingConnectionConfigurationMember(TypedDict, closed=True):
    missingConnectionConfiguration: "capo_bedrock_agent.types.missing_connection_configuration_flow_validation_details.MissingConnectionConfigurationFlowValidationDetails"


class FlowValidationDetailsMissingDefaultConditionMember(TypedDict, closed=True):
    missingDefaultCondition: "capo_bedrock_agent.types.missing_default_condition_flow_validation_details.MissingDefaultConditionFlowValidationDetails"


class FlowValidationDetailsMissingEndingNodesMember(TypedDict, closed=True):
    missingEndingNodes: "capo_bedrock_agent.types.missing_ending_nodes_flow_validation_details.MissingEndingNodesFlowValidationDetails"


class FlowValidationDetailsMissingNodeConfigurationMember(TypedDict, closed=True):
    missingNodeConfiguration: "capo_bedrock_agent.types.missing_node_configuration_flow_validation_details.MissingNodeConfigurationFlowValidationDetails"


class FlowValidationDetailsMissingNodeInputMember(TypedDict, closed=True):
    missingNodeInput: "capo_bedrock_agent.types.missing_node_input_flow_validation_details.MissingNodeInputFlowValidationDetails"


class FlowValidationDetailsMissingNodeOutputMember(TypedDict, closed=True):
    missingNodeOutput: "capo_bedrock_agent.types.missing_node_output_flow_validation_details.MissingNodeOutputFlowValidationDetails"


class FlowValidationDetailsMissingStartingNodesMember(TypedDict, closed=True):
    missingStartingNodes: "capo_bedrock_agent.types.missing_starting_nodes_flow_validation_details.MissingStartingNodesFlowValidationDetails"


class FlowValidationDetailsMultipleNodeInputConnectionsMember(TypedDict, closed=True):
    multipleNodeInputConnections: "capo_bedrock_agent.types.multiple_node_input_connections_flow_validation_details.MultipleNodeInputConnectionsFlowValidationDetails"


class FlowValidationDetailsUnfulfilledNodeInputMember(TypedDict, closed=True):
    unfulfilledNodeInput: "capo_bedrock_agent.types.unfulfilled_node_input_flow_validation_details.UnfulfilledNodeInputFlowValidationDetails"


class FlowValidationDetailsUnsatisfiedConnectionConditionsMember(
    TypedDict, closed=True
):
    unsatisfiedConnectionConditions: "capo_bedrock_agent.types.unsatisfied_connection_conditions_flow_validation_details.UnsatisfiedConnectionConditionsFlowValidationDetails"


class FlowValidationDetailsUnspecifiedMember(TypedDict, closed=True):
    unspecified: "capo_bedrock_agent.types.unspecified_flow_validation_details.UnspecifiedFlowValidationDetails"


class FlowValidationDetailsUnknownNodeInputMember(TypedDict, closed=True):
    unknownNodeInput: "capo_bedrock_agent.types.unknown_node_input_flow_validation_details.UnknownNodeInputFlowValidationDetails"


class FlowValidationDetailsUnknownNodeOutputMember(TypedDict, closed=True):
    unknownNodeOutput: "capo_bedrock_agent.types.unknown_node_output_flow_validation_details.UnknownNodeOutputFlowValidationDetails"


class FlowValidationDetailsMissingLoopInputNodeMember(TypedDict, closed=True):
    missingLoopInputNode: "capo_bedrock_agent.types.missing_loop_input_node_flow_validation_details.MissingLoopInputNodeFlowValidationDetails"


class FlowValidationDetailsMissingLoopControllerNodeMember(TypedDict, closed=True):
    missingLoopControllerNode: "capo_bedrock_agent.types.missing_loop_controller_node_flow_validation_details.MissingLoopControllerNodeFlowValidationDetails"


class FlowValidationDetailsMultipleLoopInputNodesMember(TypedDict, closed=True):
    multipleLoopInputNodes: "capo_bedrock_agent.types.multiple_loop_input_nodes_flow_validation_details.MultipleLoopInputNodesFlowValidationDetails"


class FlowValidationDetailsMultipleLoopControllerNodesMember(TypedDict, closed=True):
    multipleLoopControllerNodes: "capo_bedrock_agent.types.multiple_loop_controller_nodes_flow_validation_details.MultipleLoopControllerNodesFlowValidationDetails"


class FlowValidationDetailsLoopIncompatibleNodeTypeMember(TypedDict, closed=True):
    loopIncompatibleNodeType: "capo_bedrock_agent.types.loop_incompatible_node_type_flow_validation_details.LoopIncompatibleNodeTypeFlowValidationDetails"


class FlowValidationDetailsInvalidLoopBoundaryMember(TypedDict, closed=True):
    invalidLoopBoundary: "capo_bedrock_agent.types.invalid_loop_boundary_flow_validation_details.InvalidLoopBoundaryFlowValidationDetails"


FlowValidationDetails: TypeAlias = (
    FlowValidationDetailsCyclicConnectionMember
    | FlowValidationDetailsDuplicateConnectionsMember
    | FlowValidationDetailsDuplicateConditionExpressionMember
    | FlowValidationDetailsUnreachableNodeMember
    | FlowValidationDetailsUnknownConnectionSourceMember
    | FlowValidationDetailsUnknownConnectionSourceOutputMember
    | FlowValidationDetailsUnknownConnectionTargetMember
    | FlowValidationDetailsUnknownConnectionTargetInputMember
    | FlowValidationDetailsUnknownConnectionConditionMember
    | FlowValidationDetailsMalformedConditionExpressionMember
    | FlowValidationDetailsMalformedNodeInputExpressionMember
    | FlowValidationDetailsMismatchedNodeInputTypeMember
    | FlowValidationDetailsMismatchedNodeOutputTypeMember
    | FlowValidationDetailsIncompatibleConnectionDataTypeMember
    | FlowValidationDetailsMissingConnectionConfigurationMember
    | FlowValidationDetailsMissingDefaultConditionMember
    | FlowValidationDetailsMissingEndingNodesMember
    | FlowValidationDetailsMissingNodeConfigurationMember
    | FlowValidationDetailsMissingNodeInputMember
    | FlowValidationDetailsMissingNodeOutputMember
    | FlowValidationDetailsMissingStartingNodesMember
    | FlowValidationDetailsMultipleNodeInputConnectionsMember
    | FlowValidationDetailsUnfulfilledNodeInputMember
    | FlowValidationDetailsUnsatisfiedConnectionConditionsMember
    | FlowValidationDetailsUnspecifiedMember
    | FlowValidationDetailsUnknownNodeInputMember
    | FlowValidationDetailsUnknownNodeOutputMember
    | FlowValidationDetailsMissingLoopInputNodeMember
    | FlowValidationDetailsMissingLoopControllerNodeMember
    | FlowValidationDetailsMultipleLoopInputNodesMember
    | FlowValidationDetailsMultipleLoopControllerNodesMember
    | FlowValidationDetailsLoopIncompatibleNodeTypeMember
    | FlowValidationDetailsInvalidLoopBoundaryMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> FlowValidationDetails:
    if data.get("cyclicConnection") is not None:
        import capo_bedrock_agent.types.cyclic_connection_flow_validation_details

        return {
            "cyclicConnection": capo_bedrock_agent.types.cyclic_connection_flow_validation_details._deserialize_json(
                data["cyclicConnection"]
            )
        }
    elif data.get("duplicateConnections") is not None:
        import capo_bedrock_agent.types.duplicate_connections_flow_validation_details

        return {
            "duplicateConnections": capo_bedrock_agent.types.duplicate_connections_flow_validation_details._deserialize_json(
                data["duplicateConnections"]
            )
        }
    elif data.get("duplicateConditionExpression") is not None:
        import capo_bedrock_agent.types.duplicate_condition_expression_flow_validation_details

        return {
            "duplicateConditionExpression": capo_bedrock_agent.types.duplicate_condition_expression_flow_validation_details._deserialize_json(
                data["duplicateConditionExpression"]
            )
        }
    elif data.get("unreachableNode") is not None:
        import capo_bedrock_agent.types.unreachable_node_flow_validation_details

        return {
            "unreachableNode": capo_bedrock_agent.types.unreachable_node_flow_validation_details._deserialize_json(
                data["unreachableNode"]
            )
        }
    elif data.get("unknownConnectionSource") is not None:
        import capo_bedrock_agent.types.unknown_connection_source_flow_validation_details

        return {
            "unknownConnectionSource": capo_bedrock_agent.types.unknown_connection_source_flow_validation_details._deserialize_json(
                data["unknownConnectionSource"]
            )
        }
    elif data.get("unknownConnectionSourceOutput") is not None:
        import capo_bedrock_agent.types.unknown_connection_source_output_flow_validation_details

        return {
            "unknownConnectionSourceOutput": capo_bedrock_agent.types.unknown_connection_source_output_flow_validation_details._deserialize_json(
                data["unknownConnectionSourceOutput"]
            )
        }
    elif data.get("unknownConnectionTarget") is not None:
        import capo_bedrock_agent.types.unknown_connection_target_flow_validation_details

        return {
            "unknownConnectionTarget": capo_bedrock_agent.types.unknown_connection_target_flow_validation_details._deserialize_json(
                data["unknownConnectionTarget"]
            )
        }
    elif data.get("unknownConnectionTargetInput") is not None:
        import capo_bedrock_agent.types.unknown_connection_target_input_flow_validation_details

        return {
            "unknownConnectionTargetInput": capo_bedrock_agent.types.unknown_connection_target_input_flow_validation_details._deserialize_json(
                data["unknownConnectionTargetInput"]
            )
        }
    elif data.get("unknownConnectionCondition") is not None:
        import capo_bedrock_agent.types.unknown_connection_condition_flow_validation_details

        return {
            "unknownConnectionCondition": capo_bedrock_agent.types.unknown_connection_condition_flow_validation_details._deserialize_json(
                data["unknownConnectionCondition"]
            )
        }
    elif data.get("malformedConditionExpression") is not None:
        import capo_bedrock_agent.types.malformed_condition_expression_flow_validation_details

        return {
            "malformedConditionExpression": capo_bedrock_agent.types.malformed_condition_expression_flow_validation_details._deserialize_json(
                data["malformedConditionExpression"]
            )
        }
    elif data.get("malformedNodeInputExpression") is not None:
        import capo_bedrock_agent.types.malformed_node_input_expression_flow_validation_details

        return {
            "malformedNodeInputExpression": capo_bedrock_agent.types.malformed_node_input_expression_flow_validation_details._deserialize_json(
                data["malformedNodeInputExpression"]
            )
        }
    elif data.get("mismatchedNodeInputType") is not None:
        import capo_bedrock_agent.types.mismatched_node_input_type_flow_validation_details

        return {
            "mismatchedNodeInputType": capo_bedrock_agent.types.mismatched_node_input_type_flow_validation_details._deserialize_json(
                data["mismatchedNodeInputType"]
            )
        }
    elif data.get("mismatchedNodeOutputType") is not None:
        import capo_bedrock_agent.types.mismatched_node_output_type_flow_validation_details

        return {
            "mismatchedNodeOutputType": capo_bedrock_agent.types.mismatched_node_output_type_flow_validation_details._deserialize_json(
                data["mismatchedNodeOutputType"]
            )
        }
    elif data.get("incompatibleConnectionDataType") is not None:
        import capo_bedrock_agent.types.incompatible_connection_data_type_flow_validation_details

        return {
            "incompatibleConnectionDataType": capo_bedrock_agent.types.incompatible_connection_data_type_flow_validation_details._deserialize_json(
                data["incompatibleConnectionDataType"]
            )
        }
    elif data.get("missingConnectionConfiguration") is not None:
        import capo_bedrock_agent.types.missing_connection_configuration_flow_validation_details

        return {
            "missingConnectionConfiguration": capo_bedrock_agent.types.missing_connection_configuration_flow_validation_details._deserialize_json(
                data["missingConnectionConfiguration"]
            )
        }
    elif data.get("missingDefaultCondition") is not None:
        import capo_bedrock_agent.types.missing_default_condition_flow_validation_details

        return {
            "missingDefaultCondition": capo_bedrock_agent.types.missing_default_condition_flow_validation_details._deserialize_json(
                data["missingDefaultCondition"]
            )
        }
    elif data.get("missingEndingNodes") is not None:
        import capo_bedrock_agent.types.missing_ending_nodes_flow_validation_details

        return {
            "missingEndingNodes": capo_bedrock_agent.types.missing_ending_nodes_flow_validation_details._deserialize_json(
                data["missingEndingNodes"]
            )
        }
    elif data.get("missingNodeConfiguration") is not None:
        import capo_bedrock_agent.types.missing_node_configuration_flow_validation_details

        return {
            "missingNodeConfiguration": capo_bedrock_agent.types.missing_node_configuration_flow_validation_details._deserialize_json(
                data["missingNodeConfiguration"]
            )
        }
    elif data.get("missingNodeInput") is not None:
        import capo_bedrock_agent.types.missing_node_input_flow_validation_details

        return {
            "missingNodeInput": capo_bedrock_agent.types.missing_node_input_flow_validation_details._deserialize_json(
                data["missingNodeInput"]
            )
        }
    elif data.get("missingNodeOutput") is not None:
        import capo_bedrock_agent.types.missing_node_output_flow_validation_details

        return {
            "missingNodeOutput": capo_bedrock_agent.types.missing_node_output_flow_validation_details._deserialize_json(
                data["missingNodeOutput"]
            )
        }
    elif data.get("missingStartingNodes") is not None:
        import capo_bedrock_agent.types.missing_starting_nodes_flow_validation_details

        return {
            "missingStartingNodes": capo_bedrock_agent.types.missing_starting_nodes_flow_validation_details._deserialize_json(
                data["missingStartingNodes"]
            )
        }
    elif data.get("multipleNodeInputConnections") is not None:
        import capo_bedrock_agent.types.multiple_node_input_connections_flow_validation_details

        return {
            "multipleNodeInputConnections": capo_bedrock_agent.types.multiple_node_input_connections_flow_validation_details._deserialize_json(
                data["multipleNodeInputConnections"]
            )
        }
    elif data.get("unfulfilledNodeInput") is not None:
        import capo_bedrock_agent.types.unfulfilled_node_input_flow_validation_details

        return {
            "unfulfilledNodeInput": capo_bedrock_agent.types.unfulfilled_node_input_flow_validation_details._deserialize_json(
                data["unfulfilledNodeInput"]
            )
        }
    elif data.get("unsatisfiedConnectionConditions") is not None:
        import capo_bedrock_agent.types.unsatisfied_connection_conditions_flow_validation_details

        return {
            "unsatisfiedConnectionConditions": capo_bedrock_agent.types.unsatisfied_connection_conditions_flow_validation_details._deserialize_json(
                data["unsatisfiedConnectionConditions"]
            )
        }
    elif data.get("unspecified") is not None:
        import capo_bedrock_agent.types.unspecified_flow_validation_details

        return {
            "unspecified": capo_bedrock_agent.types.unspecified_flow_validation_details._deserialize_json(
                data["unspecified"]
            )
        }
    elif data.get("unknownNodeInput") is not None:
        import capo_bedrock_agent.types.unknown_node_input_flow_validation_details

        return {
            "unknownNodeInput": capo_bedrock_agent.types.unknown_node_input_flow_validation_details._deserialize_json(
                data["unknownNodeInput"]
            )
        }
    elif data.get("unknownNodeOutput") is not None:
        import capo_bedrock_agent.types.unknown_node_output_flow_validation_details

        return {
            "unknownNodeOutput": capo_bedrock_agent.types.unknown_node_output_flow_validation_details._deserialize_json(
                data["unknownNodeOutput"]
            )
        }
    elif data.get("missingLoopInputNode") is not None:
        import capo_bedrock_agent.types.missing_loop_input_node_flow_validation_details

        return {
            "missingLoopInputNode": capo_bedrock_agent.types.missing_loop_input_node_flow_validation_details._deserialize_json(
                data["missingLoopInputNode"]
            )
        }
    elif data.get("missingLoopControllerNode") is not None:
        import capo_bedrock_agent.types.missing_loop_controller_node_flow_validation_details

        return {
            "missingLoopControllerNode": capo_bedrock_agent.types.missing_loop_controller_node_flow_validation_details._deserialize_json(
                data["missingLoopControllerNode"]
            )
        }
    elif data.get("multipleLoopInputNodes") is not None:
        import capo_bedrock_agent.types.multiple_loop_input_nodes_flow_validation_details

        return {
            "multipleLoopInputNodes": capo_bedrock_agent.types.multiple_loop_input_nodes_flow_validation_details._deserialize_json(
                data["multipleLoopInputNodes"]
            )
        }
    elif data.get("multipleLoopControllerNodes") is not None:
        import capo_bedrock_agent.types.multiple_loop_controller_nodes_flow_validation_details

        return {
            "multipleLoopControllerNodes": capo_bedrock_agent.types.multiple_loop_controller_nodes_flow_validation_details._deserialize_json(
                data["multipleLoopControllerNodes"]
            )
        }
    elif data.get("loopIncompatibleNodeType") is not None:
        import capo_bedrock_agent.types.loop_incompatible_node_type_flow_validation_details

        return {
            "loopIncompatibleNodeType": capo_bedrock_agent.types.loop_incompatible_node_type_flow_validation_details._deserialize_json(
                data["loopIncompatibleNodeType"]
            )
        }
    elif data.get("invalidLoopBoundary") is not None:
        import capo_bedrock_agent.types.invalid_loop_boundary_flow_validation_details

        return {
            "invalidLoopBoundary": capo_bedrock_agent.types.invalid_loop_boundary_flow_validation_details._deserialize_json(
                data["invalidLoopBoundary"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("FlowValidationDetails: no recognized variant key")


def _redact_sensitive(value: FlowValidationDetails) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "duplicateConditionExpression" in value:
        import capo_bedrock_agent.types.duplicate_condition_expression_flow_validation_details

        out["duplicateConditionExpression"] = (
            capo_bedrock_agent.types.duplicate_condition_expression_flow_validation_details._redact_sensitive(
                value["duplicateConditionExpression"]
            )
        )
    return out

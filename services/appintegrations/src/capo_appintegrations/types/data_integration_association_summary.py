"""Generated from Smithy shape ``com.amazonaws.appintegrations#DataIntegrationAssociationSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_appintegrations.types.arn
    import capo_appintegrations.types.client_id
    import capo_appintegrations.types.destination_uri
    import capo_appintegrations.types.execution_configuration
    import capo_appintegrations.types.last_execution_status


class DataIntegrationAssociationSummary(TypedDict, closed=True):
    data_integration_association_arn: NotRequired["capo_appintegrations.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the DataIntegration association.</p>"""
    data_integration_arn: NotRequired["capo_appintegrations.types.arn.Arn"]
    """<p>The Amazon Resource Name (ARN) of the DataIntegration.</p>"""
    client_id: NotRequired["capo_appintegrations.types.client_id.ClientId"]
    """<p>The identifier for the client that is associated with the DataIntegration association.</p>"""
    destination_uri: NotRequired[
        "capo_appintegrations.types.destination_uri.DestinationURI"
    ]
    """<p>The URI of the data destination.</p>"""
    last_execution_status: NotRequired[
        "capo_appintegrations.types.last_execution_status.LastExecutionStatus"
    ]
    """<p>The execution status of the last job.</p>"""
    execution_configuration: NotRequired[
        "capo_appintegrations.types.execution_configuration.ExecutionConfiguration"
    ]


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> DataIntegrationAssociationSummary:
    out: DataIntegrationAssociationSummary = {}  # type: ignore[typeddict-item]
    if data.get("DataIntegrationAssociationArn") is not None:
        out["data_integration_association_arn"] = data["DataIntegrationAssociationArn"]
    if data.get("DataIntegrationArn") is not None:
        out["data_integration_arn"] = data["DataIntegrationArn"]
    if data.get("ClientId") is not None:
        out["client_id"] = data["ClientId"]
    if data.get("DestinationURI") is not None:
        out["destination_uri"] = data["DestinationURI"]
    if data.get("LastExecutionStatus") is not None:
        import capo_appintegrations.types.last_execution_status

        out["last_execution_status"] = (
            capo_appintegrations.types.last_execution_status._deserialize_json(
                data["LastExecutionStatus"]
            )
        )
    if data.get("ExecutionConfiguration") is not None:
        import capo_appintegrations.types.execution_configuration

        out["execution_configuration"] = (
            capo_appintegrations.types.execution_configuration._deserialize_json(
                data["ExecutionConfiguration"]
            )
        )
    return out

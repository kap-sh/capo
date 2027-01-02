"""Generated from Smithy shape ``com.amazonaws.evs#Connector``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_evs.types.appliance_fqdn
    import capo_evs.types.check_result
    import capo_evs.types.connector_id
    import capo_evs.types.connector_state
    import capo_evs.types.connector_type
    import capo_evs.types.connectors_checks_list
    import capo_evs.types.environment_id
    import capo_evs.types.secret_identifier
    import capo_evs.types.state_details


class Connector(TypedDict, closed=True):
    environment_id: NotRequired["capo_evs.types.environment_id.EnvironmentId"]
    """<p>The unique ID of the environment that the connector belongs to.</p>"""
    connector_id: NotRequired["capo_evs.types.connector_id.ConnectorId"]
    """<p>The unique ID of the connector.</p>"""
    type: NotRequired["capo_evs.types.connector_type.ConnectorType"]
    """<p>The type of the connector.</p>"""
    appliance_fqdn: NotRequired["capo_evs.types.appliance_fqdn.ApplianceFqdn"]
    """<p>The fully qualified domain name (FQDN) of the VCF appliance that the connector connects to.</p>"""
    secret_arn: NotRequired["capo_evs.types.secret_identifier.SecretIdentifier"]
    """<p>The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that stores the credentials for the VCF appliance.</p>"""
    state: NotRequired["capo_evs.types.connector_state.ConnectorState"]
    """<p>The state of the connector.</p>"""
    state_details: NotRequired["capo_evs.types.state_details.StateDetails"]
    """<p>A detailed description of the connector state.</p>"""
    status: NotRequired["capo_evs.types.check_result.CheckResult"]
    """<p>The status of the connector.</p>"""
    checks: NotRequired["capo_evs.types.connectors_checks_list.ConnectorsChecksList"]
    """<p>A list of checks that are run on the connector.</p>"""
    created_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the connector was created.</p>"""
    modified_at: NotRequired["datetime.datetime"]
    """<p>The date and time that the connector was modified.</p>"""


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> Connector:
    out: Connector = {}  # type: ignore[typeddict-item]
    if data.get("environmentId") is not None:
        out["environment_id"] = data["environmentId"]
    if data.get("connectorId") is not None:
        out["connector_id"] = data["connectorId"]
    if data.get("type") is not None:
        import capo_evs.types.connector_type

        out["type"] = capo_evs.types.connector_type._deserialize_aws_json_1_0(
            data["type"]
        )
    if data.get("applianceFqdn") is not None:
        out["appliance_fqdn"] = data["applianceFqdn"]
    if data.get("secretArn") is not None:
        out["secret_arn"] = data["secretArn"]
    if data.get("state") is not None:
        import capo_evs.types.connector_state

        out["state"] = capo_evs.types.connector_state._deserialize_aws_json_1_0(
            data["state"]
        )
    if data.get("stateDetails") is not None:
        out["state_details"] = data["stateDetails"]
    if data.get("status") is not None:
        import capo_evs.types.check_result

        out["status"] = capo_evs.types.check_result._deserialize_aws_json_1_0(
            data["status"]
        )
    if data.get("checks") is not None:
        import capo_evs.types.connectors_checks_list

        out["checks"] = capo_evs.types.connectors_checks_list._deserialize_aws_json_1_0(
            data["checks"]
        )
    if data.get("createdAt") is not None:
        import capo_evs.types._prelude.timestamp

        out["created_at"] = capo_evs.types._prelude.timestamp._deserialize_aws_json_1_0(
            data["createdAt"]
        )
    if data.get("modifiedAt") is not None:
        import capo_evs.types._prelude.timestamp

        out["modified_at"] = (
            capo_evs.types._prelude.timestamp._deserialize_aws_json_1_0(
                data["modifiedAt"]
            )
        )
    return out

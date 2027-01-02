"""Generated from Smithy shape ``com.amazonaws.gamelift#GetComputeAccessOutput``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_gamelift.types.aws_credentials
    import capo_gamelift.types.compute_arn
    import capo_gamelift.types.compute_name_or_arn
    import capo_gamelift.types.container_identifier_list
    import capo_gamelift.types.fleet_arn
    import capo_gamelift.types.fleet_id_or_arn
    import capo_gamelift.types.session_target


class GetComputeAccessOutput(TypedDict, closed=True):
    fleet_id: NotRequired["capo_gamelift.types.fleet_id_or_arn.FleetIdOrArn"]
    """<p>The ID of the fleet that holds the compute resource to be accessed.</p>"""
    fleet_arn: NotRequired["capo_gamelift.types.fleet_arn.FleetArn"]
    """<p>The Amazon Resource Name (<a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-arn-format.html">ARN</a>) that is assigned to a Amazon GameLift Servers fleet resource and uniquely identifies it. ARNs are unique across all Regions. Format is <code>arn:aws:gamelift:<region>::fleet/fleet-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912</code>.</p>"""
    compute_name: NotRequired[
        "capo_gamelift.types.compute_name_or_arn.ComputeNameOrArn"
    ]
    """<p>The identifier of the compute resource to be accessed. This value might be either a compute name or an instance ID.</p>"""
    compute_arn: NotRequired["capo_gamelift.types.compute_arn.ComputeArn"]
    """<p>The Amazon Resource Name (<a href="https://docs.aws.amazon.com/AmazonS3/latest/dev/s3-arn-format.html">ARN</a>) that is assigned to an Amazon GameLift Servers compute resource and uniquely identifies it. ARNs are unique across all Regions. Format is <code>arn:aws:gamelift:<region>::compute/compute-a1234567-b8c9-0d1e-2fa3-b45c6d7e8912</code>.</p>"""
    credentials: NotRequired["capo_gamelift.types.aws_credentials.AwsCredentials"]
    """<p>A set of temporary Amazon Web Services credentials for use when connecting to the compute resource with Amazon EC2 Systems Manager (SSM).</p>"""
    target: NotRequired["capo_gamelift.types.session_target.SessionTarget"]
    """<p>The instance ID where the compute resource is running.</p>"""
    container_identifiers: NotRequired[
        "capo_gamelift.types.container_identifier_list.ContainerIdentifierList"
    ]
    """<p>For a managed container fleet, a list of containers on the compute. Use the container runtime ID with Docker commands to connect to a specific container. </p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> GetComputeAccessOutput:
    out: GetComputeAccessOutput = {}  # type: ignore[typeddict-item]
    if data.get("FleetId") is not None:
        out["fleet_id"] = data["FleetId"]
    if data.get("FleetArn") is not None:
        out["fleet_arn"] = data["FleetArn"]
    if data.get("ComputeName") is not None:
        out["compute_name"] = data["ComputeName"]
    if data.get("ComputeArn") is not None:
        out["compute_arn"] = data["ComputeArn"]
    if data.get("Credentials") is not None:
        import capo_gamelift.types.aws_credentials

        out["credentials"] = (
            capo_gamelift.types.aws_credentials._deserialize_aws_json_1_1(
                data["Credentials"]
            )
        )
    if data.get("Target") is not None:
        out["target"] = data["Target"]
    if data.get("ContainerIdentifiers") is not None:
        import capo_gamelift.types.container_identifier_list

        out["container_identifiers"] = (
            capo_gamelift.types.container_identifier_list._deserialize_aws_json_1_1(
                data["ContainerIdentifiers"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> GetComputeAccessOutput:
    out: GetComputeAccessOutput = {}  # type: ignore[typeddict-item]
    if data.get("FleetId") is not None:
        out["fleet_id"] = data["FleetId"]
    if data.get("FleetArn") is not None:
        out["fleet_arn"] = data["FleetArn"]
    if data.get("ComputeName") is not None:
        out["compute_name"] = data["ComputeName"]
    if data.get("ComputeArn") is not None:
        out["compute_arn"] = data["ComputeArn"]
    if data.get("Credentials") is not None:
        import capo_gamelift.types.aws_credentials

        out["credentials"] = capo_gamelift.types.aws_credentials._deserialize_cbor(
            data["Credentials"]
        )
    if data.get("Target") is not None:
        out["target"] = data["Target"]
    if data.get("ContainerIdentifiers") is not None:
        import capo_gamelift.types.container_identifier_list

        out["container_identifiers"] = (
            capo_gamelift.types.container_identifier_list._deserialize_cbor(
                data["ContainerIdentifiers"]
            )
        )
    return out


def _redact_sensitive(value: GetComputeAccessOutput) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "credentials" in value:
        out["credentials"] = "*** Sensitive Data Redacted ***"
    return out

"""Generated from Smithy shape ``com.amazonaws.codebuild#FleetStatus``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_codebuild.types.fleet_context_code
    import capo_codebuild.types.fleet_status_code
    import capo_codebuild.types.string


class FleetStatus(TypedDict, closed=True):
    status_code: NotRequired["capo_codebuild.types.fleet_status_code.FleetStatusCode"]
    """<p>The status code of the compute fleet. Valid values include:</p> <ul> <li> <p> <code>CREATING</code>: The compute fleet is being created.</p> </li> <li> <p> <code>UPDATING</code>: The compute fleet is being updated.</p> </li> <li> <p> <code>ROTATING</code>: The compute fleet is being rotated.</p> </li> <li> <p> <code>PENDING_DELETION</code>: The compute fleet is pending deletion.</p> </li> <li> <p> <code>DELETING</code>: The compute fleet is being deleted.</p> </li> <li> <p> <code>CREATE_FAILED</code>: The compute fleet has failed to create.</p> </li> <li> <p> <code>UPDATE_ROLLBACK_FAILED</code>: The compute fleet has failed to update and could not rollback to previous state.</p> </li> <li> <p> <code>ACTIVE</code>: The compute fleet has succeeded and is active.</p> </li> </ul>"""
    context: NotRequired["capo_codebuild.types.fleet_context_code.FleetContextCode"]
    """<p>Additional information about a compute fleet. Valid values include:</p> <ul> <li> <p> <code>CREATE_FAILED</code>: The compute fleet has failed to create.</p> </li> <li> <p> <code>UPDATE_FAILED</code>: The compute fleet has failed to update.</p> </li> </ul>"""
    message: NotRequired["capo_codebuild.types.string.String"]
    """<p>A message associated with the status of a compute fleet.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> FleetStatus:
    out: FleetStatus = {}  # type: ignore[typeddict-item]
    if data.get("statusCode") is not None:
        import capo_codebuild.types.fleet_status_code

        out["status_code"] = (
            capo_codebuild.types.fleet_status_code._deserialize_aws_json_1_1(
                data["statusCode"]
            )
        )
    if data.get("context") is not None:
        import capo_codebuild.types.fleet_context_code

        out["context"] = (
            capo_codebuild.types.fleet_context_code._deserialize_aws_json_1_1(
                data["context"]
            )
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> FleetStatus:
    out: FleetStatus = {}  # type: ignore[typeddict-item]
    if data.get("statusCode") is not None:
        import capo_codebuild.types.fleet_status_code

        out["status_code"] = capo_codebuild.types.fleet_status_code._deserialize_cbor(
            data["statusCode"]
        )
    if data.get("context") is not None:
        import capo_codebuild.types.fleet_context_code

        out["context"] = capo_codebuild.types.fleet_context_code._deserialize_cbor(
            data["context"]
        )
    if data.get("message") is not None:
        out["message"] = data["message"]
    return out

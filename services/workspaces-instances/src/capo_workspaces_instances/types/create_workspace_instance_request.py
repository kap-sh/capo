"""Generated from Smithy shape ``com.amazonaws.workspacesinstances#CreateWorkspaceInstanceRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_workspaces_instances.types.billing_configuration
    import capo_workspaces_instances.types.client_token
    import capo_workspaces_instances.types.managed_instance_request
    import capo_workspaces_instances.types.tag_list


class CreateWorkspaceInstanceRequest(TypedDict, closed=True):
    client_token: NotRequired[
        "capo_workspaces_instances.types.client_token.ClientToken"
    ]
    """<p>Unique token to ensure idempotent instance creation, preventing duplicate workspace launches.</p>"""
    tags: NotRequired["capo_workspaces_instances.types.tag_list.TagList"]
    """<p>Optional metadata tags for categorizing and managing WorkSpaces Instances.</p>"""
    managed_instance: "capo_workspaces_instances.types.managed_instance_request.ManagedInstanceRequest"
    """<p>Comprehensive configuration settings for the WorkSpaces Instance, including network, compute, and storage parameters.</p>"""
    billing_configuration: NotRequired[
        "capo_workspaces_instances.types.billing_configuration.BillingConfiguration"
    ]
    """<p>Optional billing configuration for the WorkSpace Instance. Allows customers to specify their preferred billing mode when creating a new instance. Defaults to hourly billing if not specified.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateWorkspaceInstanceRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_workspaces_instances.types.tag_list

        out["Tags"] = capo_workspaces_instances.types.tag_list._serialize_aws_json_1_0(
            value["tags"]
        )
    import capo_workspaces_instances.types.managed_instance_request

    out["ManagedInstance"] = (
        capo_workspaces_instances.types.managed_instance_request._serialize_aws_json_1_0(
            value["managed_instance"]
        )
    )
    if "billing_configuration" in value:
        import capo_workspaces_instances.types.billing_configuration

        out["BillingConfiguration"] = (
            capo_workspaces_instances.types.billing_configuration._serialize_aws_json_1_0(
                value["billing_configuration"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateWorkspaceInstanceRequest) -> dict:
    out: dict = {}
    if "client_token" in value:
        out["ClientToken"] = value["client_token"]
    if "tags" in value:
        import capo_workspaces_instances.types.tag_list

        out["Tags"] = capo_workspaces_instances.types.tag_list._serialize_cbor(
            value["tags"]
        )
    import capo_workspaces_instances.types.managed_instance_request

    out["ManagedInstance"] = (
        capo_workspaces_instances.types.managed_instance_request._serialize_cbor(
            value["managed_instance"]
        )
    )
    if "billing_configuration" in value:
        import capo_workspaces_instances.types.billing_configuration

        out["BillingConfiguration"] = (
            capo_workspaces_instances.types.billing_configuration._serialize_cbor(
                value["billing_configuration"]
            )
        )
    return out


def _redact_sensitive(value: CreateWorkspaceInstanceRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "client_token" in value:
        out["client_token"] = "*** Sensitive Data Redacted ***"
    if "managed_instance" in value:
        import capo_workspaces_instances.types.managed_instance_request

        out["managed_instance"] = (
            capo_workspaces_instances.types.managed_instance_request._redact_sensitive(
                value["managed_instance"]
            )
        )
    return out

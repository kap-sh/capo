"""Generated from Smithy shape ``com.amazonaws.imagebuilder#UpdateLifecyclePolicyRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_imagebuilder.types.client_token
    import capo_imagebuilder.types.lifecycle_policy_arn
    import capo_imagebuilder.types.lifecycle_policy_details
    import capo_imagebuilder.types.lifecycle_policy_resource_selection
    import capo_imagebuilder.types.lifecycle_policy_resource_type
    import capo_imagebuilder.types.lifecycle_policy_status
    import capo_imagebuilder.types.non_empty_string
    import capo_imagebuilder.types.role_name_or_arn


class UpdateLifecyclePolicyRequest(TypedDict, closed=True):
    lifecycle_policy_arn: (
        "capo_imagebuilder.types.lifecycle_policy_arn.LifecyclePolicyArn"
    )
    """<p>The Amazon Resource Name (ARN) of the lifecycle policy resource.</p>"""
    description: NotRequired["capo_imagebuilder.types.non_empty_string.NonEmptyString"]
    """<p>Optional description for the lifecycle policy. Because the update replaces the entire configuration, omitting this property removes any existing description.</p>"""
    status: NotRequired[
        "capo_imagebuilder.types.lifecycle_policy_status.LifecyclePolicyStatus"
    ]
    """<p>Indicates whether the lifecycle policy resource is enabled. Defaults to <code>ENABLED</code> when omitted, so updating a disabled policy without setting this property re-enables it.</p>"""
    execution_role: "capo_imagebuilder.types.role_name_or_arn.RoleNameOrArn"
    """<p>The name or Amazon Resource Name (ARN) for the IAM role you create that grants Image Builder access to run lifecycle actions.</p>"""
    resource_type: "capo_imagebuilder.types.lifecycle_policy_resource_type.LifecyclePolicyResourceType"
    """<p>The type of image resource that the lifecycle policy applies to. The value must match the policy's existing resource type. You can't change the resource type of an existing lifecycle policy.</p>"""
    policy_details: (
        "capo_imagebuilder.types.lifecycle_policy_details.LifecyclePolicyDetails"
    )
    """<p>The configuration details for a lifecycle policy resource.</p>"""
    resource_selection: "capo_imagebuilder.types.lifecycle_policy_resource_selection.LifecyclePolicyResourceSelection"
    """<p>Selection criteria for resources that the lifecycle policy applies to. You must specify exactly one selection criteria: either recipes or a tag map, not both.</p>"""
    client_token: "capo_imagebuilder.types.client_token.ClientToken"
    """<p>A unique, case-sensitive identifier you provide to ensure that the operation runs no more than one time. If you retry a request with the same client token, Image Builder returns the original response without running the operation again. For more information, see <a href="https://docs.aws.amazon.com/AWSEC2/latest/APIReference/Run_Instance_Idempotency.html">Ensuring idempotency</a> in the <i>Amazon EC2 API Reference</i>.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateLifecyclePolicyRequest) -> dict:
    out: dict = {}
    out["lifecyclePolicyArn"] = value["lifecycle_policy_arn"]
    if "description" in value:
        out["description"] = value["description"]
    if "status" in value:
        import capo_imagebuilder.types.lifecycle_policy_status

        out["status"] = capo_imagebuilder.types.lifecycle_policy_status._serialize_json(
            value["status"]
        )
    out["executionRole"] = value["execution_role"]
    import capo_imagebuilder.types.lifecycle_policy_resource_type

    out["resourceType"] = (
        capo_imagebuilder.types.lifecycle_policy_resource_type._serialize_json(
            value["resource_type"]
        )
    )
    import capo_imagebuilder.types.lifecycle_policy_details

    out["policyDetails"] = (
        capo_imagebuilder.types.lifecycle_policy_details._serialize_json(
            value["policy_details"]
        )
    )
    import capo_imagebuilder.types.lifecycle_policy_resource_selection

    out["resourceSelection"] = (
        capo_imagebuilder.types.lifecycle_policy_resource_selection._serialize_json(
            value["resource_selection"]
        )
    )
    out["clientToken"] = value["client_token"]
    return out

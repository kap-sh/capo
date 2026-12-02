"""Generated from Smithy shape ``com.amazonaws.dlm#LifecyclePolicy``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_dlm.types.default_policy
    import capo_dlm.types.execution_role_arn
    import capo_dlm.types.gettable_policy_state_values
    import capo_dlm.types.policy_arn
    import capo_dlm.types.policy_class_values
    import capo_dlm.types.policy_description
    import capo_dlm.types.policy_details
    import capo_dlm.types.policy_id
    import capo_dlm.types.status_message
    import capo_dlm.types.tag_map
    import capo_dlm.types.timestamp


class LifecyclePolicy(TypedDict, closed=True):
    policy_id: NotRequired["capo_dlm.types.policy_id.PolicyId"]
    """<p>The identifier of the lifecycle policy.</p>"""
    description: NotRequired["capo_dlm.types.policy_description.PolicyDescription"]
    """<p>The description of the lifecycle policy.</p>"""
    state: NotRequired[
        "capo_dlm.types.gettable_policy_state_values.GettablePolicyStateValues"
    ]
    """<p>The activation state of the lifecycle policy.</p>"""
    status_message: NotRequired["capo_dlm.types.status_message.StatusMessage"]
    """<p>The description of the status.</p>"""
    execution_role_arn: NotRequired[
        "capo_dlm.types.execution_role_arn.ExecutionRoleArn"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM role used to run the operations specified by the lifecycle policy.</p>"""
    date_created: NotRequired["capo_dlm.types.timestamp.Timestamp"]
    """<p>The local date and time when the lifecycle policy was created.</p>"""
    date_modified: NotRequired["capo_dlm.types.timestamp.Timestamp"]
    """<p>The local date and time when the lifecycle policy was last modified.</p>"""
    policy_details: NotRequired["capo_dlm.types.policy_details.PolicyDetails"]
    """<p>The configuration of the lifecycle policy</p>"""
    tags: NotRequired["capo_dlm.types.tag_map.TagMap"]
    """<p>The tags.</p>"""
    policy_arn: NotRequired["capo_dlm.types.policy_arn.PolicyArn"]
    """<p>The Amazon Resource Name (ARN) of the policy.</p>"""
    default_policy: NotRequired["capo_dlm.types.default_policy.DefaultPolicy"]
    """<p>Indicates whether the policy is a default lifecycle policy or a custom lifecycle policy.</p> <ul> <li> <p> <code>true</code> - the policy is a default policy.</p> </li> <li> <p> <code>false</code> - the policy is a custom policy or a MultiAvailabilityZone policy.</p> </li> </ul>"""
    policy_class: NotRequired["capo_dlm.types.policy_class_values.PolicyClassValues"]
    """<p>The class of the lifecycle policy. Returned only for policies that have a class. Currently, the only value returned is <code>MULTI_AVAILABILITY_ZONE_POLICY</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: LifecyclePolicy) -> dict:
    out: dict = {}
    if "policy_id" in value:
        out["PolicyId"] = value["policy_id"]
    if "description" in value:
        out["Description"] = value["description"]
    if "state" in value:
        import capo_dlm.types.gettable_policy_state_values

        out["State"] = capo_dlm.types.gettable_policy_state_values.serialize_json(
            value["state"]
        )
    if "status_message" in value:
        out["StatusMessage"] = value["status_message"]
    if "execution_role_arn" in value:
        out["ExecutionRoleArn"] = value["execution_role_arn"]
    if "date_created" in value:
        import capo_dlm.types.timestamp

        out["DateCreated"] = capo_dlm.types.timestamp.serialize_json(
            value["date_created"]
        )
    if "date_modified" in value:
        import capo_dlm.types.timestamp

        out["DateModified"] = capo_dlm.types.timestamp.serialize_json(
            value["date_modified"]
        )
    if "policy_details" in value:
        import capo_dlm.types.policy_details

        out["PolicyDetails"] = capo_dlm.types.policy_details.serialize_json(
            value["policy_details"]
        )
    if "tags" in value:
        import capo_dlm.types.tag_map

        out["Tags"] = capo_dlm.types.tag_map.serialize_json(value["tags"])
    if "policy_arn" in value:
        out["PolicyArn"] = value["policy_arn"]
    if "default_policy" in value:
        out["DefaultPolicy"] = value["default_policy"]
    if "policy_class" in value:
        import capo_dlm.types.policy_class_values

        out["PolicyClass"] = capo_dlm.types.policy_class_values.serialize_json(
            value["policy_class"]
        )
    return out


def deserialize_json(data: dict) -> LifecyclePolicy:
    out: LifecyclePolicy = {}  # type: ignore[typeddict-item]
    if data.get("PolicyId") is not None:
        out["policy_id"] = data["PolicyId"]
    if data.get("Description") is not None:
        out["description"] = data["Description"]
    if data.get("State") is not None:
        import capo_dlm.types.gettable_policy_state_values

        out["state"] = capo_dlm.types.gettable_policy_state_values.deserialize_json(
            data["State"]
        )
    if data.get("StatusMessage") is not None:
        out["status_message"] = data["StatusMessage"]
    if data.get("ExecutionRoleArn") is not None:
        out["execution_role_arn"] = data["ExecutionRoleArn"]
    if data.get("DateCreated") is not None:
        import capo_dlm.types.timestamp

        out["date_created"] = capo_dlm.types.timestamp.deserialize_json(
            data["DateCreated"]
        )
    if data.get("DateModified") is not None:
        import capo_dlm.types.timestamp

        out["date_modified"] = capo_dlm.types.timestamp.deserialize_json(
            data["DateModified"]
        )
    if data.get("PolicyDetails") is not None:
        import capo_dlm.types.policy_details

        out["policy_details"] = capo_dlm.types.policy_details.deserialize_json(
            data["PolicyDetails"]
        )
    if data.get("Tags") is not None:
        import capo_dlm.types.tag_map

        out["tags"] = capo_dlm.types.tag_map.deserialize_json(data["Tags"])
    if data.get("PolicyArn") is not None:
        out["policy_arn"] = data["PolicyArn"]
    if data.get("DefaultPolicy") is not None:
        out["default_policy"] = data["DefaultPolicy"]
    if data.get("PolicyClass") is not None:
        import capo_dlm.types.policy_class_values

        out["policy_class"] = capo_dlm.types.policy_class_values.deserialize_json(
            data["PolicyClass"]
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.deadline#UpdateQueueRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_deadline.types.allowed_storage_profile_ids
    import capo_deadline.types.client_token
    import capo_deadline.types.default_queue_budget_action
    import capo_deadline.types.description
    import capo_deadline.types.farm_id
    import capo_deadline.types.iam_role_arn
    import capo_deadline.types.job_attachment_settings
    import capo_deadline.types.job_run_as_user
    import capo_deadline.types.queue_id
    import capo_deadline.types.required_file_system_location_names
    import capo_deadline.types.resource_name
    import capo_deadline.types.scheduling_configuration


class UpdateQueueRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID to update in the queue."""
    queue_id: "capo_deadline.types.queue_id.QueueId"
    """The queue ID to update."""
    client_token: NotRequired["capo_deadline.types.client_token.ClientToken"]
    """The idempotency token to update in the queue."""
    display_name: NotRequired["capo_deadline.types.resource_name.ResourceName"]
    """<p>The display name of the queue to update.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>"""
    description: NotRequired["capo_deadline.types.description.Description"]
    """<p>The description of the queue to update.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>"""
    default_budget_action: NotRequired[
        "capo_deadline.types.default_queue_budget_action.DefaultQueueBudgetAction"
    ]
    """The default action to take for a queue update if a budget isn't configured."""
    job_attachment_settings: NotRequired[
        "capo_deadline.types.job_attachment_settings.JobAttachmentSettings"
    ]
    """The job attachment settings to update for the queue."""
    role_arn: NotRequired["capo_deadline.types.iam_role_arn.IamRoleArn"]
    """The IAM role ARN that's used to run jobs from this queue."""
    job_run_as_user: NotRequired["capo_deadline.types.job_run_as_user.JobRunAsUser"]
    """Update the jobs in the queue to run as a specified POSIX user."""
    required_file_system_location_names_to_add: NotRequired[
        "capo_deadline.types.required_file_system_location_names.RequiredFileSystemLocationNames"
    ]
    """The required file system location names to add to the queue."""
    required_file_system_location_names_to_remove: NotRequired[
        "capo_deadline.types.required_file_system_location_names.RequiredFileSystemLocationNames"
    ]
    """The required file system location names to remove from the queue."""
    allowed_storage_profile_ids_to_add: NotRequired[
        "capo_deadline.types.allowed_storage_profile_ids.AllowedStorageProfileIds"
    ]
    """The storage profile IDs to add."""
    allowed_storage_profile_ids_to_remove: NotRequired[
        "capo_deadline.types.allowed_storage_profile_ids.AllowedStorageProfileIds"
    ]
    """The storage profile ID to remove."""
    scheduling_configuration: NotRequired[
        "capo_deadline.types.scheduling_configuration.SchedulingConfiguration"
    ]
    """The scheduling configuration for the queue. This configuration determines how workers are assigned to jobs in the queue. When updating the scheduling configuration, the entire configuration is replaced. In-progress tasks run to completion before the new scheduling configuration takes effect."""


# --- restJson1 ser/de ---
def _serialize_json(value: UpdateQueueRequest) -> dict:
    out: dict = {}
    if "display_name" in value:
        out["displayName"] = value["display_name"]
    if "description" in value:
        out["description"] = value["description"]
    if "default_budget_action" in value:
        import capo_deadline.types.default_queue_budget_action

        out["defaultBudgetAction"] = (
            capo_deadline.types.default_queue_budget_action._serialize_json(
                value["default_budget_action"]
            )
        )
    if "job_attachment_settings" in value:
        import capo_deadline.types.job_attachment_settings

        out["jobAttachmentSettings"] = (
            capo_deadline.types.job_attachment_settings._serialize_json(
                value["job_attachment_settings"]
            )
        )
    if "role_arn" in value:
        out["roleArn"] = value["role_arn"]
    if "job_run_as_user" in value:
        import capo_deadline.types.job_run_as_user

        out["jobRunAsUser"] = capo_deadline.types.job_run_as_user._serialize_json(
            value["job_run_as_user"]
        )
    if "required_file_system_location_names_to_add" in value:
        import capo_deadline.types.required_file_system_location_names

        out["requiredFileSystemLocationNamesToAdd"] = (
            capo_deadline.types.required_file_system_location_names._serialize_json(
                value["required_file_system_location_names_to_add"]
            )
        )
    if "required_file_system_location_names_to_remove" in value:
        import capo_deadline.types.required_file_system_location_names

        out["requiredFileSystemLocationNamesToRemove"] = (
            capo_deadline.types.required_file_system_location_names._serialize_json(
                value["required_file_system_location_names_to_remove"]
            )
        )
    if "allowed_storage_profile_ids_to_add" in value:
        import capo_deadline.types.allowed_storage_profile_ids

        out["allowedStorageProfileIdsToAdd"] = (
            capo_deadline.types.allowed_storage_profile_ids._serialize_json(
                value["allowed_storage_profile_ids_to_add"]
            )
        )
    if "allowed_storage_profile_ids_to_remove" in value:
        import capo_deadline.types.allowed_storage_profile_ids

        out["allowedStorageProfileIdsToRemove"] = (
            capo_deadline.types.allowed_storage_profile_ids._serialize_json(
                value["allowed_storage_profile_ids_to_remove"]
            )
        )
    if "scheduling_configuration" in value:
        import capo_deadline.types.scheduling_configuration

        out["schedulingConfiguration"] = (
            capo_deadline.types.scheduling_configuration._serialize_json(
                value["scheduling_configuration"]
            )
        )
    return out


def _redact_sensitive(value: UpdateQueueRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out

"""Generated from Smithy shape ``com.amazonaws.deadline#CreateQueueRequest``."""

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
    import capo_deadline.types.required_file_system_location_names
    import capo_deadline.types.resource_name
    import capo_deadline.types.scheduling_configuration
    import capo_deadline.types.tags


class CreateQueueRequest(TypedDict, closed=True):
    farm_id: "capo_deadline.types.farm_id.FarmId"
    """The farm ID of the farm to connect to the queue."""
    client_token: NotRequired["capo_deadline.types.client_token.ClientToken"]
    """The unique token which the server uses to recognize retries of the same request."""
    display_name: "capo_deadline.types.resource_name.ResourceName"
    """<p>The display name of the queue.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>"""
    description: NotRequired["capo_deadline.types.description.Description"]
    """<p>The description of the queue.</p> <important> <p>This field can store any content. Escape or encode this content before displaying it on a webpage or any other system that might interpret the content of this field.</p> </important>"""
    default_budget_action: NotRequired[
        "capo_deadline.types.default_queue_budget_action.DefaultQueueBudgetAction"
    ]
    """The default action to take on a queue if a budget isn't configured."""
    job_attachment_settings: NotRequired[
        "capo_deadline.types.job_attachment_settings.JobAttachmentSettings"
    ]
    """The job attachment settings for the queue. These are the Amazon S3 bucket name and the Amazon S3 prefix."""
    role_arn: NotRequired["capo_deadline.types.iam_role_arn.IamRoleArn"]
    """The IAM role ARN that workers will use while running jobs for this queue."""
    job_run_as_user: NotRequired["capo_deadline.types.job_run_as_user.JobRunAsUser"]
    """The jobs in the queue run as the specified POSIX user."""
    required_file_system_location_names: NotRequired[
        "capo_deadline.types.required_file_system_location_names.RequiredFileSystemLocationNames"
    ]
    """The file system location name to include in the queue."""
    allowed_storage_profile_ids: NotRequired[
        "capo_deadline.types.allowed_storage_profile_ids.AllowedStorageProfileIds"
    ]
    """The storage profile IDs to include in the queue."""
    tags: NotRequired["capo_deadline.types.tags.Tags"]
    """Each tag consists of a tag key and a tag value. Tag keys and values are both required, but tag values can be empty strings."""
    scheduling_configuration: NotRequired[
        "capo_deadline.types.scheduling_configuration.SchedulingConfiguration"
    ]
    """The scheduling configuration for the queue. This configuration determines how workers are assigned to jobs in the queue. If not specified, the queue defaults to the <code>priorityFifo</code> scheduling configuration."""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateQueueRequest) -> dict:
    out: dict = {}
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
    if "required_file_system_location_names" in value:
        import capo_deadline.types.required_file_system_location_names

        out["requiredFileSystemLocationNames"] = (
            capo_deadline.types.required_file_system_location_names._serialize_json(
                value["required_file_system_location_names"]
            )
        )
    if "allowed_storage_profile_ids" in value:
        import capo_deadline.types.allowed_storage_profile_ids

        out["allowedStorageProfileIds"] = (
            capo_deadline.types.allowed_storage_profile_ids._serialize_json(
                value["allowed_storage_profile_ids"]
            )
        )
    if "tags" in value:
        import capo_deadline.types.tags

        out["tags"] = capo_deadline.types.tags._serialize_json(value["tags"])
    if "scheduling_configuration" in value:
        import capo_deadline.types.scheduling_configuration

        out["schedulingConfiguration"] = (
            capo_deadline.types.scheduling_configuration._serialize_json(
                value["scheduling_configuration"]
            )
        )
    return out


def _redact_sensitive(value: CreateQueueRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "description" in value:
        out["description"] = "*** Sensitive Data Redacted ***"
    return out

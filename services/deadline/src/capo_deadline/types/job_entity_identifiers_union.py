"""Generated from Smithy shape ``com.amazonaws.deadline#JobEntityIdentifiersUnion``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_deadline.errors import SerializationError
from capo_deadline.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_deadline.types.environment_details_identifiers
    import capo_deadline.types.job_attachment_details_identifiers
    import capo_deadline.types.job_details_identifiers
    import capo_deadline.types.step_details_identifiers


class JobEntityIdentifiersUnionJobDetailsMember(TypedDict, closed=True):
    jobDetails: "capo_deadline.types.job_details_identifiers.JobDetailsIdentifiers"


class JobEntityIdentifiersUnionJobAttachmentDetailsMember(TypedDict, closed=True):
    jobAttachmentDetails: "capo_deadline.types.job_attachment_details_identifiers.JobAttachmentDetailsIdentifiers"


class JobEntityIdentifiersUnionStepDetailsMember(TypedDict, closed=True):
    stepDetails: "capo_deadline.types.step_details_identifiers.StepDetailsIdentifiers"


class JobEntityIdentifiersUnionEnvironmentDetailsMember(TypedDict, closed=True):
    environmentDetails: "capo_deadline.types.environment_details_identifiers.EnvironmentDetailsIdentifiers"


JobEntityIdentifiersUnion: TypeAlias = (
    JobEntityIdentifiersUnionJobDetailsMember
    | JobEntityIdentifiersUnionJobAttachmentDetailsMember
    | JobEntityIdentifiersUnionStepDetailsMember
    | JobEntityIdentifiersUnionEnvironmentDetailsMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: JobEntityIdentifiersUnion) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"JobEntityIdentifiersUnion: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "jobDetails" in value:
        import capo_deadline.types.job_details_identifiers

        return {
            "jobDetails": capo_deadline.types.job_details_identifiers._serialize_json(
                value["jobDetails"]
            )
        }
    elif "jobAttachmentDetails" in value:
        import capo_deadline.types.job_attachment_details_identifiers

        return {
            "jobAttachmentDetails": capo_deadline.types.job_attachment_details_identifiers._serialize_json(
                value["jobAttachmentDetails"]
            )
        }
    elif "stepDetails" in value:
        import capo_deadline.types.step_details_identifiers

        return {
            "stepDetails": capo_deadline.types.step_details_identifiers._serialize_json(
                value["stepDetails"]
            )
        }
    elif "environmentDetails" in value:
        import capo_deadline.types.environment_details_identifiers

        return {
            "environmentDetails": capo_deadline.types.environment_details_identifiers._serialize_json(
                value["environmentDetails"]
            )
        }
    else:
        raise SerializationError("JobEntityIdentifiersUnion: no variant present")

"""Generated from Smithy shape ``com.amazonaws.kiroadmin#UpdateProfileRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.profile_arn
    import capo_kiro_admin.types.profile_description
    import capo_kiro_admin.types.profile_name
    import capo_kiro_admin.types.reference_tracker_configuration
    import capo_kiro_admin.types.resource_arn


class UpdateProfileRequest(TypedDict, closed=True):
    profile_arn: "capo_kiro_admin.types.profile_arn.ProfileArn"
    """The Amazon Resource Name (ARN) of the profile to update."""
    profile_name: NotRequired["capo_kiro_admin.types.profile_name.ProfileName"]
    """The new name of the profile. If you don't specify a name, the profile keeps its current name."""
    description: NotRequired[
        "capo_kiro_admin.types.profile_description.ProfileDescription"
    ]
    """The new description of the profile. If you don't specify a description, the profile keeps its current description."""
    reference_tracker_configuration: NotRequired[
        "capo_kiro_admin.types.reference_tracker_configuration.ReferenceTrackerConfiguration"
    ]
    """The new configuration for code suggestions that match publicly available code. If you don't specify it, the profile keeps its current configuration."""
    kms_key_arn: NotRequired["capo_kiro_admin.types.resource_arn.ResourceArn"]
    """The Amazon Resource Name (ARN) of a customer managed AWS KMS key that Kiro uses to encrypt the profile's data. Specify a key ARN, not a key ID, alias name, or alias ARN. If you don't specify a key, Kiro uses an AWS owned key, even if the profile currently uses a customer managed key. To keep using a customer managed key, specify its ARN in every UpdateProfile request."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateProfileRequest) -> dict:
    out: dict = {}
    out["profileArn"] = value["profile_arn"]
    if "profile_name" in value:
        out["profileName"] = value["profile_name"]
    if "description" in value:
        out["description"] = value["description"]
    if "reference_tracker_configuration" in value:
        import capo_kiro_admin.types.reference_tracker_configuration

        out["referenceTrackerConfiguration"] = (
            capo_kiro_admin.types.reference_tracker_configuration._serialize_aws_json_1_0(
                value["reference_tracker_configuration"]
            )
        )
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: UpdateProfileRequest) -> dict:
    out: dict = {}
    out["profileArn"] = value["profile_arn"]
    if "profile_name" in value:
        out["profileName"] = value["profile_name"]
    if "description" in value:
        out["description"] = value["description"]
    if "reference_tracker_configuration" in value:
        import capo_kiro_admin.types.reference_tracker_configuration

        out["referenceTrackerConfiguration"] = (
            capo_kiro_admin.types.reference_tracker_configuration._serialize_cbor(
                value["reference_tracker_configuration"]
            )
        )
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    return out

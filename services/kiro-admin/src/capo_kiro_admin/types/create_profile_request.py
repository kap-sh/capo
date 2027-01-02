"""Generated from Smithy shape ``com.amazonaws.kiroadmin#CreateProfileRequest``."""

from typing import TYPE_CHECKING, Any

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_kiro_admin.types.idempotency_token
    import capo_kiro_admin.types.identity_source
    import capo_kiro_admin.types.profile_description
    import capo_kiro_admin.types.profile_name
    import capo_kiro_admin.types.reference_tracker_configuration
    import capo_kiro_admin.types.resource_arn
    import capo_kiro_admin.types.tag_list


class CreateProfileRequest(TypedDict, closed=True):
    identity_source: "capo_kiro_admin.types.identity_source.IdentitySource"
    """The identity source whose users and groups can use Kiro through this profile."""
    profile_name: "capo_kiro_admin.types.profile_name.ProfileName"
    """The name of the profile."""
    description: NotRequired[
        "capo_kiro_admin.types.profile_description.ProfileDescription"
    ]
    """A description of the profile."""
    reference_tracker_configuration: "capo_kiro_admin.types.reference_tracker_configuration.ReferenceTrackerConfiguration"
    """The configuration for code suggestions that match publicly available code."""
    client_token: NotRequired[
        "capo_kiro_admin.types.idempotency_token.IdempotencyToken"
    ]
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token within 8 hours, Kiro returns the profile that the first request created. If you reuse the token with a different identity source, profile name, or reference tracker configuration, the request fails with a `ConflictException`. If you don't specify a client token, the AWS SDK generates one."""
    kms_key_arn: NotRequired["capo_kiro_admin.types.resource_arn.ResourceArn"]
    """The Amazon Resource Name (ARN) of a customer managed AWS KMS key that Kiro uses to encrypt the profile's data. Specify a key ARN, not a key ID, alias name, or alias ARN. If you don't specify a key, Kiro uses an AWS owned key."""
    tags: NotRequired["capo_kiro_admin.types.tag_list.TagList"]
    """The tags to attach to the profile. Each tag is a key-value pair."""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: CreateProfileRequest) -> dict:
    out: dict = {}
    import capo_kiro_admin.types.identity_source

    out["identitySource"] = (
        capo_kiro_admin.types.identity_source._serialize_aws_json_1_0(
            value["identity_source"]
        )
    )
    out["profileName"] = value["profile_name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_kiro_admin.types.reference_tracker_configuration

    out["referenceTrackerConfiguration"] = (
        capo_kiro_admin.types.reference_tracker_configuration._serialize_aws_json_1_0(
            value["reference_tracker_configuration"]
        )
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    if "tags" in value:
        import capo_kiro_admin.types.tag_list

        out["tags"] = capo_kiro_admin.types.tag_list._serialize_aws_json_1_0(
            value["tags"]
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: CreateProfileRequest) -> dict:
    out: dict = {}
    import capo_kiro_admin.types.identity_source

    out["identitySource"] = capo_kiro_admin.types.identity_source._serialize_cbor(
        value["identity_source"]
    )
    out["profileName"] = value["profile_name"]
    if "description" in value:
        out["description"] = value["description"]
    import capo_kiro_admin.types.reference_tracker_configuration

    out["referenceTrackerConfiguration"] = (
        capo_kiro_admin.types.reference_tracker_configuration._serialize_cbor(
            value["reference_tracker_configuration"]
        )
    )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    if "kms_key_arn" in value:
        out["kmsKeyArn"] = value["kms_key_arn"]
    if "tags" in value:
        import capo_kiro_admin.types.tag_list

        out["tags"] = capo_kiro_admin.types.tag_list._serialize_cbor(value["tags"])
    return out


def _redact_sensitive(value: CreateProfileRequest) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "identity_source" in value:
        import capo_kiro_admin.types.identity_source

        out["identity_source"] = (
            capo_kiro_admin.types.identity_source._redact_sensitive(
                value["identity_source"]
            )
        )
    return out

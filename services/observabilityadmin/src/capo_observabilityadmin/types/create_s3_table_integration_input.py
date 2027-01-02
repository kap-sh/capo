"""Generated from Smithy shape ``com.amazonaws.observabilityadmin#CreateS3TableIntegrationInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_observabilityadmin.types.encryption
    import capo_observabilityadmin.types.resource_arn
    import capo_observabilityadmin.types.tag_map_input


class CreateS3TableIntegrationInput(TypedDict, closed=True):
    encryption: "capo_observabilityadmin.types.encryption.Encryption"
    """<p>The encryption configuration for the S3 Table integration, including the encryption algorithm and KMS key settings.</p>"""
    role_arn: "capo_observabilityadmin.types.resource_arn.ResourceArn"
    """<p>The Amazon Resource Name (ARN) of the IAM role that grants permissions for the S3 Table integration to access necessary resources.</p>"""
    tags: NotRequired["capo_observabilityadmin.types.tag_map_input.TagMapInput"]
    """<p>The key-value pairs to associate with the S3 Table integration resource for categorization and management purposes.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: CreateS3TableIntegrationInput) -> dict:
    out: dict = {}
    import capo_observabilityadmin.types.encryption

    out["Encryption"] = capo_observabilityadmin.types.encryption._serialize_json(
        value["encryption"]
    )
    out["RoleArn"] = value["role_arn"]
    if "tags" in value:
        import capo_observabilityadmin.types.tag_map_input

        out["Tags"] = capo_observabilityadmin.types.tag_map_input._serialize_json(
            value["tags"]
        )
    return out

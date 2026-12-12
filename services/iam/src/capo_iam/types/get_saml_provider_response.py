"""Generated from Smithy shape ``com.amazonaws.iam#GetSAMLProviderResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_iam._protocol.xml import Element

if TYPE_CHECKING:
    import capo_iam.types.assertion_encryption_mode_type
    import capo_iam.types.context_provider
    import capo_iam.types.date_type
    import capo_iam.types.identity_center_instance_arn_type
    import capo_iam.types.identity_store_arn_type
    import capo_iam.types.private_key_id_type
    import capo_iam.types.private_key_list
    import capo_iam.types.saml_key_hash_list_type
    import capo_iam.types.saml_metadata_document_type
    import capo_iam.types.tag_list_type


class GetSAMLProviderResponse(TypedDict, closed=True):
    saml_provider_uuid: NotRequired[
        "capo_iam.types.private_key_id_type.privateKeyIdType"
    ]
    """<p>The unique identifier assigned to the SAML provider.</p>"""
    saml_metadata_document: NotRequired[
        "capo_iam.types.saml_metadata_document_type.SAMLMetadataDocumentType"
    ]
    """<p>The XML metadata document that includes information about an identity provider.</p>"""
    context_provider: NotRequired["capo_iam.types.context_provider.ContextProvider"]
    """<p>The trusted identity propagation context provider configuration associated with the SAML provider. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_ContextProvider.html">ContextProvider</a>.</p> <p>This element is returned only when a trusted identity propagation context provider is configured for the SAML provider.</p>"""
    saml_key_hashes: NotRequired[
        "capo_iam.types.saml_key_hash_list_type.SAMLKeyHashListType"
    ]
    """<p>The key hashes associated with the SAML provider, grouped by identity provider issuer. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/APIReference/API_SAMLKeyHashEntry.html">SAMLKeyHashEntry</a>.</p>"""
    create_date: NotRequired["capo_iam.types.date_type.dateType"]
    """<p>The date and time when the SAML provider was created.</p>"""
    valid_until: NotRequired["capo_iam.types.date_type.dateType"]
    """<p>The expiration date and time for the SAML provider.</p>"""
    tags: NotRequired["capo_iam.types.tag_list_type.tagListType"]
    """<p>A list of tags that are attached to the specified IAM SAML provider. The returned list of tags is sorted by tag key. For more information about tagging, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags.html">Tagging IAM resources</a> in the <i>IAM User Guide</i>.</p>"""
    assertion_encryption_mode: NotRequired[
        "capo_iam.types.assertion_encryption_mode_type.assertionEncryptionModeType"
    ]
    """<p>Specifies the encryption setting for the SAML provider.</p>"""
    private_key_list: NotRequired["capo_iam.types.private_key_list.privateKeyList"]
    """<p>The private key metadata for the SAML provider.</p>"""
    identity_center_instance_arn: NotRequired[
        "capo_iam.types.identity_center_instance_arn_type.identityCenterInstanceArnType"
    ]
    """<p>The Amazon Resource Name (ARN) of the IAM Identity Center instance associated with the SAML provider.</p> <p>For the format, see <a href="https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_InstanceMetadata.html">InstanceMetadata</a> in the <i>IAM Identity Center API Reference</i>.</p> <p>This element is returned only when an IAM Identity Center instance is associated with the SAML provider.</p>"""
    identity_store_arn: NotRequired[
        "capo_iam.types.identity_store_arn_type.identityStoreArnType"
    ]
    """<p>The Amazon Resource Name (ARN) of the identity store that is resolved from the associated IAM Identity Center instance.</p> <p>For the format, see <a href="https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_InstanceMetadata.html">InstanceMetadata</a> in the <i>IAM Identity Center API Reference</i>.</p> <p>This element is returned only when an IAM Identity Center instance is associated with the SAML provider.</p>"""


# --- awsQuery ser/de ---
def serialize_query(
    value: GetSAMLProviderResponse, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "saml_provider_uuid" in value:
        pairs.append(
            (f"{key_prefix}SAMLProviderUUID", str(value["saml_provider_uuid"]))
        )
    if "saml_metadata_document" in value:
        pairs.append(
            (f"{key_prefix}SAMLMetadataDocument", str(value["saml_metadata_document"]))
        )
    if "context_provider" in value:
        import capo_iam.types.context_provider

        capo_iam.types.context_provider.serialize_query(
            value["context_provider"], pairs, f"{key_prefix}ContextProvider"
        )
    if "saml_key_hashes" in value:
        import capo_iam.types.saml_key_hash_list_type

        capo_iam.types.saml_key_hash_list_type.serialize_query(
            value["saml_key_hashes"], pairs, f"{key_prefix}SAMLKeyHashes"
        )
    if "create_date" in value:
        import capo_iam.types.date_type

        capo_iam.types.date_type.serialize_query(
            value["create_date"], pairs, f"{key_prefix}CreateDate"
        )
    if "valid_until" in value:
        import capo_iam.types.date_type

        capo_iam.types.date_type.serialize_query(
            value["valid_until"], pairs, f"{key_prefix}ValidUntil"
        )
    if "tags" in value:
        import capo_iam.types.tag_list_type

        capo_iam.types.tag_list_type.serialize_query(
            value["tags"], pairs, f"{key_prefix}Tags"
        )
    if "assertion_encryption_mode" in value:
        import capo_iam.types.assertion_encryption_mode_type

        capo_iam.types.assertion_encryption_mode_type.serialize_query(
            value["assertion_encryption_mode"],
            pairs,
            f"{key_prefix}AssertionEncryptionMode",
        )
    if "private_key_list" in value:
        import capo_iam.types.private_key_list

        capo_iam.types.private_key_list.serialize_query(
            value["private_key_list"], pairs, f"{key_prefix}PrivateKeyList"
        )
    if "identity_center_instance_arn" in value:
        pairs.append(
            (
                f"{key_prefix}IdentityCenterInstanceArn",
                str(value["identity_center_instance_arn"]),
            )
        )
    if "identity_store_arn" in value:
        pairs.append(
            (f"{key_prefix}IdentityStoreArn", str(value["identity_store_arn"]))
        )


def deserialize_query(el: Element) -> GetSAMLProviderResponse:
    out: GetSAMLProviderResponse = {}  # type: ignore[typeddict-item]
    child_saml_provider_uuid = el.find("SAMLProviderUUID")
    if child_saml_provider_uuid is not None:
        out["saml_provider_uuid"] = str(child_saml_provider_uuid.text or "")
    child_saml_metadata_document = el.find("SAMLMetadataDocument")
    if child_saml_metadata_document is not None:
        out["saml_metadata_document"] = str(child_saml_metadata_document.text or "")
    child_context_provider = el.find("ContextProvider")
    if child_context_provider is not None:
        import capo_iam.types.context_provider

        out["context_provider"] = capo_iam.types.context_provider.deserialize_query(
            child_context_provider
        )
    child_saml_key_hashes = el.find("SAMLKeyHashes")
    if child_saml_key_hashes is not None:
        import capo_iam.types.saml_key_hash_list_type

        out["saml_key_hashes"] = (
            capo_iam.types.saml_key_hash_list_type.deserialize_query(
                child_saml_key_hashes
            )
        )
    child_create_date = el.find("CreateDate")
    if child_create_date is not None:
        import capo_iam.types.date_type

        out["create_date"] = capo_iam.types.date_type.deserialize_query(
            child_create_date
        )
    child_valid_until = el.find("ValidUntil")
    if child_valid_until is not None:
        import capo_iam.types.date_type

        out["valid_until"] = capo_iam.types.date_type.deserialize_query(
            child_valid_until
        )
    child_tags = el.find("Tags")
    if child_tags is not None:
        import capo_iam.types.tag_list_type

        out["tags"] = capo_iam.types.tag_list_type.deserialize_query(child_tags)
    child_assertion_encryption_mode = el.find("AssertionEncryptionMode")
    if child_assertion_encryption_mode is not None:
        import capo_iam.types.assertion_encryption_mode_type

        out["assertion_encryption_mode"] = (
            capo_iam.types.assertion_encryption_mode_type.deserialize_query(
                child_assertion_encryption_mode
            )
        )
    child_private_key_list = el.find("PrivateKeyList")
    if child_private_key_list is not None:
        import capo_iam.types.private_key_list

        out["private_key_list"] = capo_iam.types.private_key_list.deserialize_query(
            child_private_key_list
        )
    child_identity_center_instance_arn = el.find("IdentityCenterInstanceArn")
    if child_identity_center_instance_arn is not None:
        out["identity_center_instance_arn"] = str(
            child_identity_center_instance_arn.text or ""
        )
    child_identity_store_arn = el.find("IdentityStoreArn")
    if child_identity_store_arn is not None:
        out["identity_store_arn"] = str(child_identity_store_arn.text or "")
    return out

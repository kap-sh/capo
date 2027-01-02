"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#TemplateV4``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_pca_connector_ad.errors import DeserializationError

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.certificate_validity
    import capo_pca_connector_ad.types.enrollment_flags_v4
    import capo_pca_connector_ad.types.extensions_v4
    import capo_pca_connector_ad.types.general_flags_v4
    import capo_pca_connector_ad.types.hash_algorithm
    import capo_pca_connector_ad.types.private_key_attributes_v4
    import capo_pca_connector_ad.types.private_key_flags_v4
    import capo_pca_connector_ad.types.subject_name_flags_v4
    import capo_pca_connector_ad.types.template_name_list


class TemplateV4(TypedDict, closed=True):
    certificate_validity: (
        "capo_pca_connector_ad.types.certificate_validity.CertificateValidity"
    )
    """<p>Certificate validity describes the validity and renewal periods of a certificate.</p>"""
    superseded_templates: NotRequired[
        "capo_pca_connector_ad.types.template_name_list.TemplateNameList"
    ]
    """<p>List of templates in Active Directory that are superseded by this template.</p>"""
    private_key_attributes: (
        "capo_pca_connector_ad.types.private_key_attributes_v4.PrivateKeyAttributesV4"
    )
    """<p>Private key attributes allow you to specify the minimal key length, key spec, key usage, and cryptographic providers for the private key of a certificate for v4 templates. V4 templates allow you to use either Key Storage Providers or Legacy Cryptographic Service Providers. You specify the cryptography provider category in private key flags.</p>"""
    private_key_flags: (
        "capo_pca_connector_ad.types.private_key_flags_v4.PrivateKeyFlagsV4"
    )
    """<p>Private key flags for v4 templates specify the client compatibility, if the private key can be exported, if user input is required when using a private key, if an alternate signature algorithm should be used, and if certificates are renewed using the same private key.</p>"""
    enrollment_flags: (
        "capo_pca_connector_ad.types.enrollment_flags_v4.EnrollmentFlagsV4"
    )
    """<p>Enrollment flags describe the enrollment settings for certificates using the existing private key and deleting expired or revoked certificates.</p>"""
    subject_name_flags: (
        "capo_pca_connector_ad.types.subject_name_flags_v4.SubjectNameFlagsV4"
    )
    """<p>Subject name flags describe the subject name and subject alternate name that is included in a certificate.</p>"""
    general_flags: "capo_pca_connector_ad.types.general_flags_v4.GeneralFlagsV4"
    """<p>General flags describe whether the template is used for computers or users and if the template can be used with autoenrollment.</p>"""
    hash_algorithm: NotRequired[
        "capo_pca_connector_ad.types.hash_algorithm.HashAlgorithm"
    ]
    """<p>Specifies the hash algorithm used to hash the private key. Hash algorithm can only be specified when using Key Storage Providers.</p>"""
    extensions: "capo_pca_connector_ad.types.extensions_v4.ExtensionsV4"
    """<p>Extensions describe the key usage extensions and application policies for a template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateV4) -> dict:
    out: dict = {}
    import capo_pca_connector_ad.types.certificate_validity

    out["CertificateValidity"] = (
        capo_pca_connector_ad.types.certificate_validity._serialize_json(
            value["certificate_validity"]
        )
    )
    if "superseded_templates" in value:
        import capo_pca_connector_ad.types.template_name_list

        out["SupersededTemplates"] = (
            capo_pca_connector_ad.types.template_name_list._serialize_json(
                value["superseded_templates"]
            )
        )
    import capo_pca_connector_ad.types.private_key_attributes_v4

    out["PrivateKeyAttributes"] = (
        capo_pca_connector_ad.types.private_key_attributes_v4._serialize_json(
            value["private_key_attributes"]
        )
    )
    import capo_pca_connector_ad.types.private_key_flags_v4

    out["PrivateKeyFlags"] = (
        capo_pca_connector_ad.types.private_key_flags_v4._serialize_json(
            value["private_key_flags"]
        )
    )
    import capo_pca_connector_ad.types.enrollment_flags_v4

    out["EnrollmentFlags"] = (
        capo_pca_connector_ad.types.enrollment_flags_v4._serialize_json(
            value["enrollment_flags"]
        )
    )
    import capo_pca_connector_ad.types.subject_name_flags_v4

    out["SubjectNameFlags"] = (
        capo_pca_connector_ad.types.subject_name_flags_v4._serialize_json(
            value["subject_name_flags"]
        )
    )
    import capo_pca_connector_ad.types.general_flags_v4

    out["GeneralFlags"] = capo_pca_connector_ad.types.general_flags_v4._serialize_json(
        value["general_flags"]
    )
    if "hash_algorithm" in value:
        import capo_pca_connector_ad.types.hash_algorithm

        out["HashAlgorithm"] = (
            capo_pca_connector_ad.types.hash_algorithm._serialize_json(
                value["hash_algorithm"]
            )
        )
    import capo_pca_connector_ad.types.extensions_v4

    out["Extensions"] = capo_pca_connector_ad.types.extensions_v4._serialize_json(
        value["extensions"]
    )
    return out


def _deserialize_json(data: dict) -> TemplateV4:
    out: TemplateV4 = {}  # type: ignore[typeddict-item]
    if data.get("CertificateValidity") is not None:
        import capo_pca_connector_ad.types.certificate_validity

        out["certificate_validity"] = (
            capo_pca_connector_ad.types.certificate_validity._deserialize_json(
                data["CertificateValidity"]
            )
        )
    else:
        raise DeserializationError("TemplateV4.certificate_validity required")
    if data.get("SupersededTemplates") is not None:
        import capo_pca_connector_ad.types.template_name_list

        out["superseded_templates"] = (
            capo_pca_connector_ad.types.template_name_list._deserialize_json(
                data["SupersededTemplates"]
            )
        )
    if data.get("PrivateKeyAttributes") is not None:
        import capo_pca_connector_ad.types.private_key_attributes_v4

        out["private_key_attributes"] = (
            capo_pca_connector_ad.types.private_key_attributes_v4._deserialize_json(
                data["PrivateKeyAttributes"]
            )
        )
    else:
        raise DeserializationError("TemplateV4.private_key_attributes required")
    if data.get("PrivateKeyFlags") is not None:
        import capo_pca_connector_ad.types.private_key_flags_v4

        out["private_key_flags"] = (
            capo_pca_connector_ad.types.private_key_flags_v4._deserialize_json(
                data["PrivateKeyFlags"]
            )
        )
    else:
        raise DeserializationError("TemplateV4.private_key_flags required")
    if data.get("EnrollmentFlags") is not None:
        import capo_pca_connector_ad.types.enrollment_flags_v4

        out["enrollment_flags"] = (
            capo_pca_connector_ad.types.enrollment_flags_v4._deserialize_json(
                data["EnrollmentFlags"]
            )
        )
    else:
        raise DeserializationError("TemplateV4.enrollment_flags required")
    if data.get("SubjectNameFlags") is not None:
        import capo_pca_connector_ad.types.subject_name_flags_v4

        out["subject_name_flags"] = (
            capo_pca_connector_ad.types.subject_name_flags_v4._deserialize_json(
                data["SubjectNameFlags"]
            )
        )
    else:
        raise DeserializationError("TemplateV4.subject_name_flags required")
    if data.get("GeneralFlags") is not None:
        import capo_pca_connector_ad.types.general_flags_v4

        out["general_flags"] = (
            capo_pca_connector_ad.types.general_flags_v4._deserialize_json(
                data["GeneralFlags"]
            )
        )
    else:
        raise DeserializationError("TemplateV4.general_flags required")
    if data.get("HashAlgorithm") is not None:
        import capo_pca_connector_ad.types.hash_algorithm

        out["hash_algorithm"] = (
            capo_pca_connector_ad.types.hash_algorithm._deserialize_json(
                data["HashAlgorithm"]
            )
        )
    if data.get("Extensions") is not None:
        import capo_pca_connector_ad.types.extensions_v4

        out["extensions"] = capo_pca_connector_ad.types.extensions_v4._deserialize_json(
            data["Extensions"]
        )
    else:
        raise DeserializationError("TemplateV4.extensions required")
    return out

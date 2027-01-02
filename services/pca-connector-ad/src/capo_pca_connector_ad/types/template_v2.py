"""Generated from Smithy shape ``com.amazonaws.pcaconnectorad#TemplateV2``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_pca_connector_ad.errors import DeserializationError

if TYPE_CHECKING:
    import capo_pca_connector_ad.types.certificate_validity
    import capo_pca_connector_ad.types.enrollment_flags_v2
    import capo_pca_connector_ad.types.extensions_v2
    import capo_pca_connector_ad.types.general_flags_v2
    import capo_pca_connector_ad.types.private_key_attributes_v2
    import capo_pca_connector_ad.types.private_key_flags_v2
    import capo_pca_connector_ad.types.subject_name_flags_v2
    import capo_pca_connector_ad.types.template_name_list


class TemplateV2(TypedDict, closed=True):
    certificate_validity: (
        "capo_pca_connector_ad.types.certificate_validity.CertificateValidity"
    )
    """<p>Certificate validity describes the validity and renewal periods of a certificate.</p>"""
    superseded_templates: NotRequired[
        "capo_pca_connector_ad.types.template_name_list.TemplateNameList"
    ]
    """<p>List of templates in Active Directory that are superseded by this template.</p>"""
    private_key_attributes: (
        "capo_pca_connector_ad.types.private_key_attributes_v2.PrivateKeyAttributesV2"
    )
    """<p>Private key attributes allow you to specify the minimal key length, key spec, and cryptographic providers for the private key of a certificate for v2 templates. V2 templates allow you to use Legacy Cryptographic Service Providers.</p>"""
    private_key_flags: (
        "capo_pca_connector_ad.types.private_key_flags_v2.PrivateKeyFlagsV2"
    )
    """<p>Private key flags for v2 templates specify the client compatibility, if the private key can be exported, and if user input is required when using a private key. </p>"""
    enrollment_flags: (
        "capo_pca_connector_ad.types.enrollment_flags_v2.EnrollmentFlagsV2"
    )
    """<p>Enrollment flags describe the enrollment settings for certificates such as using the existing private key and deleting expired or revoked certificates.</p>"""
    subject_name_flags: (
        "capo_pca_connector_ad.types.subject_name_flags_v2.SubjectNameFlagsV2"
    )
    """<p>Subject name flags describe the subject name and subject alternate name that is included in a certificate.</p>"""
    general_flags: "capo_pca_connector_ad.types.general_flags_v2.GeneralFlagsV2"
    """<p>General flags describe whether the template is used for computers or users and if the template can be used with autoenrollment.</p>"""
    extensions: "capo_pca_connector_ad.types.extensions_v2.ExtensionsV2"
    """<p>Extensions describe the key usage extensions and application policies for a template.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: TemplateV2) -> dict:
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
    import capo_pca_connector_ad.types.private_key_attributes_v2

    out["PrivateKeyAttributes"] = (
        capo_pca_connector_ad.types.private_key_attributes_v2._serialize_json(
            value["private_key_attributes"]
        )
    )
    import capo_pca_connector_ad.types.private_key_flags_v2

    out["PrivateKeyFlags"] = (
        capo_pca_connector_ad.types.private_key_flags_v2._serialize_json(
            value["private_key_flags"]
        )
    )
    import capo_pca_connector_ad.types.enrollment_flags_v2

    out["EnrollmentFlags"] = (
        capo_pca_connector_ad.types.enrollment_flags_v2._serialize_json(
            value["enrollment_flags"]
        )
    )
    import capo_pca_connector_ad.types.subject_name_flags_v2

    out["SubjectNameFlags"] = (
        capo_pca_connector_ad.types.subject_name_flags_v2._serialize_json(
            value["subject_name_flags"]
        )
    )
    import capo_pca_connector_ad.types.general_flags_v2

    out["GeneralFlags"] = capo_pca_connector_ad.types.general_flags_v2._serialize_json(
        value["general_flags"]
    )
    import capo_pca_connector_ad.types.extensions_v2

    out["Extensions"] = capo_pca_connector_ad.types.extensions_v2._serialize_json(
        value["extensions"]
    )
    return out


def _deserialize_json(data: dict) -> TemplateV2:
    out: TemplateV2 = {}  # type: ignore[typeddict-item]
    if data.get("CertificateValidity") is not None:
        import capo_pca_connector_ad.types.certificate_validity

        out["certificate_validity"] = (
            capo_pca_connector_ad.types.certificate_validity._deserialize_json(
                data["CertificateValidity"]
            )
        )
    else:
        raise DeserializationError("TemplateV2.certificate_validity required")
    if data.get("SupersededTemplates") is not None:
        import capo_pca_connector_ad.types.template_name_list

        out["superseded_templates"] = (
            capo_pca_connector_ad.types.template_name_list._deserialize_json(
                data["SupersededTemplates"]
            )
        )
    if data.get("PrivateKeyAttributes") is not None:
        import capo_pca_connector_ad.types.private_key_attributes_v2

        out["private_key_attributes"] = (
            capo_pca_connector_ad.types.private_key_attributes_v2._deserialize_json(
                data["PrivateKeyAttributes"]
            )
        )
    else:
        raise DeserializationError("TemplateV2.private_key_attributes required")
    if data.get("PrivateKeyFlags") is not None:
        import capo_pca_connector_ad.types.private_key_flags_v2

        out["private_key_flags"] = (
            capo_pca_connector_ad.types.private_key_flags_v2._deserialize_json(
                data["PrivateKeyFlags"]
            )
        )
    else:
        raise DeserializationError("TemplateV2.private_key_flags required")
    if data.get("EnrollmentFlags") is not None:
        import capo_pca_connector_ad.types.enrollment_flags_v2

        out["enrollment_flags"] = (
            capo_pca_connector_ad.types.enrollment_flags_v2._deserialize_json(
                data["EnrollmentFlags"]
            )
        )
    else:
        raise DeserializationError("TemplateV2.enrollment_flags required")
    if data.get("SubjectNameFlags") is not None:
        import capo_pca_connector_ad.types.subject_name_flags_v2

        out["subject_name_flags"] = (
            capo_pca_connector_ad.types.subject_name_flags_v2._deserialize_json(
                data["SubjectNameFlags"]
            )
        )
    else:
        raise DeserializationError("TemplateV2.subject_name_flags required")
    if data.get("GeneralFlags") is not None:
        import capo_pca_connector_ad.types.general_flags_v2

        out["general_flags"] = (
            capo_pca_connector_ad.types.general_flags_v2._deserialize_json(
                data["GeneralFlags"]
            )
        )
    else:
        raise DeserializationError("TemplateV2.general_flags required")
    if data.get("Extensions") is not None:
        import capo_pca_connector_ad.types.extensions_v2

        out["extensions"] = capo_pca_connector_ad.types.extensions_v2._deserialize_json(
            data["Extensions"]
        )
    else:
        raise DeserializationError("TemplateV2.extensions required")
    return out

"""Generated from Smithy shape ``com.amazonaws.acm#InventoryCertificateIdentity``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.identity_identifier_list
    import capo_acm.types.inventory_boolean


class InventoryCertificateIdentity(TypedDict, closed=True):
    subject: NotRequired["str"]
    """The subject distinguished name. Absent for a certificate without a subject."""
    identifiers: "capo_acm.types.identity_identifier_list.IdentityIdentifierList"
    """The names the certificate identifies, such as its DNS subject alternative names. Holds at most the first 100 names. HasAdditionalIdentifiers says whether there are more. For every name, see SubjectAlternativeNames in the certificate's X509Details."""
    has_additional_identifiers: NotRequired[
        "capo_acm.types.inventory_boolean.InventoryBoolean"
    ]
    """Whether the certificate has more identifiers than are returned in Identifiers. If true, only the first 100 are returned. If false, Identifiers holds them all."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryCertificateIdentity) -> dict:
    out: dict = {}
    if "subject" in value:
        out["Subject"] = value["subject"]
    import capo_acm.types.identity_identifier_list

    out["Identifiers"] = capo_acm.types.identity_identifier_list.serialize_aws_json_1_1(
        value["identifiers"]
    )
    if "has_additional_identifiers" in value:
        out["HasAdditionalIdentifiers"] = value["has_additional_identifiers"]
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryCertificateIdentity:
    out: InventoryCertificateIdentity = {}  # type: ignore[typeddict-item]
    if data.get("Subject") is not None:
        out["subject"] = data["Subject"]
    if data.get("Identifiers") is not None:
        import capo_acm.types.identity_identifier_list

        out["identifiers"] = (
            capo_acm.types.identity_identifier_list.deserialize_aws_json_1_1(
                data["Identifiers"]
            )
        )
    else:
        out["identifiers"] = []
    if data.get("HasAdditionalIdentifiers") is not None:
        out["has_additional_identifiers"] = data["HasAdditionalIdentifiers"]
    return out

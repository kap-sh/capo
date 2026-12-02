"""Generated from Smithy shape ``com.amazonaws.acm#InventoryCertificate``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

from capo_acm.errors import DeserializationError

if TYPE_CHECKING:
    import capo_acm.types.certificate_health_severity
    import capo_acm.types.content_hash_identifier
    import capo_acm.types.finding_counts
    import capo_acm.types.inventory_certificate_identity
    import capo_acm.types.inventory_x509_details
    import capo_acm.types.material_type
    import capo_acm.types.validity_window


class InventoryCertificate(TypedDict, closed=True):
    identifier: "capo_acm.types.content_hash_identifier.ContentHashIdentifier"
    """The certificate's identifier in the inventory."""
    material_type: "capo_acm.types.material_type.MaterialType"
    """The kind of certificate."""
    validity: "capo_acm.types.validity_window.ValidityWindow"
    """When the certificate is valid."""
    identity: (
        "capo_acm.types.inventory_certificate_identity.InventoryCertificateIdentity"
    )
    """Who or what the certificate identifies."""
    usage_count: "int"
    """How many places the certificate was observed in use, counted when the certificate was last collected. It can lag the TotalCount of ListInventoryUsages. It can also differ from InUseByCount in a related ACM certificate's metadata. InUseByCount is the length of the InUseBy list in ACM when the inventory last read it, not what the inventory observed."""
    finding_counts: NotRequired["capo_acm.types.finding_counts.FindingCounts"]
    """Counts of open findings by severity. Absent until findings have been evaluated for this certificate."""
    x509_details: NotRequired[
        "capo_acm.types.inventory_x509_details.InventoryX509Details"
    ]
    """Details of an X.509 certificate. Present when MaterialType is X509_CERTIFICATE."""
    highest_finding_severity: NotRequired[
        "capo_acm.types.certificate_health_severity.CertificateHealthSeverity"
    ]
    """The certificate's health. CRITICAL to INFORMATIONAL is the highest severity among the open findings of the series in which the certificate is a current certificate. HEALTHY means rules apply and none has an open finding. NOT_APPLICABLE means no rule applies to the certificate. NOT_EVALUATED means its findings have not been evaluated yet. SearchInventory returns it for every certificate."""
    related_resource_count: NotRequired["int"]
    """How many related resources the certificate has. These are the ACM certificates, AWS Private Certificate Authority (AWS Private CA) certificates, and AWS Private CA certificate authorities that ListInventoryRelatedResources lists for it. It is a whole number, 0 or more, with no upper bound. 0 means the certificate has none. It is counted each time the inventory updates the certificate, so it can lag the TotalCount of ListInventoryRelatedResources until the next update. Absent when it has not been counted for this certificate."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryCertificate) -> dict:
    out: dict = {}
    out["Identifier"] = value["identifier"]
    import capo_acm.types.material_type

    out["MaterialType"] = capo_acm.types.material_type.serialize_aws_json_1_1(
        value["material_type"]
    )
    import capo_acm.types.validity_window

    out["Validity"] = capo_acm.types.validity_window.serialize_aws_json_1_1(
        value["validity"]
    )
    import capo_acm.types.inventory_certificate_identity

    out["Identity"] = (
        capo_acm.types.inventory_certificate_identity.serialize_aws_json_1_1(
            value["identity"]
        )
    )
    out["UsageCount"] = value["usage_count"]
    if "finding_counts" in value:
        import capo_acm.types.finding_counts

        out["FindingCounts"] = capo_acm.types.finding_counts.serialize_aws_json_1_1(
            value["finding_counts"]
        )
    if "x509_details" in value:
        import capo_acm.types.inventory_x509_details

        out["X509Details"] = (
            capo_acm.types.inventory_x509_details.serialize_aws_json_1_1(
                value["x509_details"]
            )
        )
    if "highest_finding_severity" in value:
        import capo_acm.types.certificate_health_severity

        out["HighestFindingSeverity"] = (
            capo_acm.types.certificate_health_severity.serialize_aws_json_1_1(
                value["highest_finding_severity"]
            )
        )
    if "related_resource_count" in value:
        out["RelatedResourceCount"] = value["related_resource_count"]
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryCertificate:
    out: InventoryCertificate = {}  # type: ignore[typeddict-item]
    if data.get("Identifier") is not None:
        out["identifier"] = data["Identifier"]
    else:
        out["identifier"] = ""
    if data.get("MaterialType") is not None:
        import capo_acm.types.material_type

        out["material_type"] = capo_acm.types.material_type.deserialize_aws_json_1_1(
            data["MaterialType"]
        )
    else:
        import typing

        out["material_type"] = typing.cast(
            "capo_acm.types.material_type.MaterialType", ""
        )
    if data.get("Validity") is not None:
        import capo_acm.types.validity_window

        out["validity"] = capo_acm.types.validity_window.deserialize_aws_json_1_1(
            data["Validity"]
        )
    else:
        raise DeserializationError("InventoryCertificate.validity required")
    if data.get("Identity") is not None:
        import capo_acm.types.inventory_certificate_identity

        out["identity"] = (
            capo_acm.types.inventory_certificate_identity.deserialize_aws_json_1_1(
                data["Identity"]
            )
        )
    else:
        raise DeserializationError("InventoryCertificate.identity required")
    if data.get("UsageCount") is not None:
        out["usage_count"] = data["UsageCount"]
    else:
        out["usage_count"] = 0
    if data.get("FindingCounts") is not None:
        import capo_acm.types.finding_counts

        out["finding_counts"] = capo_acm.types.finding_counts.deserialize_aws_json_1_1(
            data["FindingCounts"]
        )
    if data.get("X509Details") is not None:
        import capo_acm.types.inventory_x509_details

        out["x509_details"] = (
            capo_acm.types.inventory_x509_details.deserialize_aws_json_1_1(
                data["X509Details"]
            )
        )
    if data.get("HighestFindingSeverity") is not None:
        import capo_acm.types.certificate_health_severity

        out["highest_finding_severity"] = (
            capo_acm.types.certificate_health_severity.deserialize_aws_json_1_1(
                data["HighestFindingSeverity"]
            )
        )
    if data.get("RelatedResourceCount") is not None:
        out["related_resource_count"] = data["RelatedResourceCount"]
    return out

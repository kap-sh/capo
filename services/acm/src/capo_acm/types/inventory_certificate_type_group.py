"""Generated from Smithy shape ``com.amazonaws.acm#InventoryCertificateTypeGroup``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.inventory_aggregate_group_list
    import capo_acm.types.inventory_certificate_type


class InventoryCertificateTypeGroup(TypedDict, closed=True):
    certificate_type: (
        "capo_acm.types.inventory_certificate_type.InventoryCertificateType"
    )
    """The certificate type these groups count."""
    certificate_count: "int"
    """The number of certificates of this type in the organization's inventory, evaluated or not. It comes from the same precomputed counts as GetInventoryInsightsOutput.CertificateCount."""
    groups: "capo_acm.types.inventory_aggregate_group_list.InventoryAggregateGroupList"
    """The severity groups of this certificate type, with the CertificateHealthSeverity value as each group's Value."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryCertificateTypeGroup) -> dict:
    out: dict = {}
    import capo_acm.types.inventory_certificate_type

    out["CertificateType"] = (
        capo_acm.types.inventory_certificate_type.serialize_aws_json_1_1(
            value["certificate_type"]
        )
    )
    out["CertificateCount"] = value["certificate_count"]
    import capo_acm.types.inventory_aggregate_group_list

    out["Groups"] = (
        capo_acm.types.inventory_aggregate_group_list.serialize_aws_json_1_1(
            value["groups"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryCertificateTypeGroup:
    out: InventoryCertificateTypeGroup = {}  # type: ignore[typeddict-item]
    if data.get("CertificateType") is not None:
        import capo_acm.types.inventory_certificate_type

        out["certificate_type"] = (
            capo_acm.types.inventory_certificate_type.deserialize_aws_json_1_1(
                data["CertificateType"]
            )
        )
    else:
        import typing

        out["certificate_type"] = typing.cast(
            "capo_acm.types.inventory_certificate_type.InventoryCertificateType", ""
        )
    if data.get("CertificateCount") is not None:
        out["certificate_count"] = data["CertificateCount"]
    else:
        out["certificate_count"] = 0
    if data.get("Groups") is not None:
        import capo_acm.types.inventory_aggregate_group_list

        out["groups"] = (
            capo_acm.types.inventory_aggregate_group_list.deserialize_aws_json_1_1(
                data["Groups"]
            )
        )
    else:
        out["groups"] = []
    return out

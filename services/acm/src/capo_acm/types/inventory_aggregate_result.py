"""Generated from Smithy shape ``com.amazonaws.acm#InventoryAggregateResult``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_acm.types.inventory_aggregate
    import capo_acm.types.inventory_aggregate_group_list
    import capo_acm.types.inventory_aggregate_status
    import capo_acm.types.inventory_certificate_type_group_list


class InventoryAggregateResult(TypedDict, closed=True):
    aggregate: "capo_acm.types.inventory_aggregate.InventoryAggregate"
    """The aggregate this result reports."""
    status: "capo_acm.types.inventory_aggregate_status.InventoryAggregateStatus"
    """COMPLETE results include Groups; FAILED results omit them."""
    updated_at: NotRequired["datetime.datetime"]
    """When this aggregate's counts were last recomputed, in UTC. EXPIRY_WINDOW measures days remaining from this time. Absent when Status is FAILED, or when the organization's counts have not been computed yet."""
    groups: NotRequired[
        "capo_acm.types.inventory_aggregate_group_list.InventoryAggregateGroupList"
    ]
    """Present only when Status is COMPLETE. Can be empty for a ranked aggregate."""
    other_count: NotRequired["int"]
    """The total count of certificates in ranked groups beyond the 100 returned. Absent when every group was returned."""
    certificate_type_groups: NotRequired[
        "capo_acm.types.inventory_certificate_type_group_list.InventoryCertificateTypeGroupList"
    ]
    """The severity groups of each certificate type. Present only on a COMPLETE HIGHEST_FINDING_SEVERITY result requested with GroupBy CERTIFICATE_TYPE. Groups still holds the severity groups of all certificate types. A certificate type with no certificates is omitted. The rest are ordered alphabetically by CertificateType value."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryAggregateResult) -> dict:
    out: dict = {}
    import capo_acm.types.inventory_aggregate

    out["Aggregate"] = capo_acm.types.inventory_aggregate.serialize_aws_json_1_1(
        value["aggregate"]
    )
    import capo_acm.types.inventory_aggregate_status

    out["Status"] = capo_acm.types.inventory_aggregate_status.serialize_aws_json_1_1(
        value["status"]
    )
    if "updated_at" in value:
        import capo_acm.types._prelude.timestamp

        out["UpdatedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["updated_at"]
        )
    if "groups" in value:
        import capo_acm.types.inventory_aggregate_group_list

        out["Groups"] = (
            capo_acm.types.inventory_aggregate_group_list.serialize_aws_json_1_1(
                value["groups"]
            )
        )
    if "other_count" in value:
        out["OtherCount"] = value["other_count"]
    if "certificate_type_groups" in value:
        import capo_acm.types.inventory_certificate_type_group_list

        out["CertificateTypeGroups"] = (
            capo_acm.types.inventory_certificate_type_group_list.serialize_aws_json_1_1(
                value["certificate_type_groups"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryAggregateResult:
    out: InventoryAggregateResult = {}  # type: ignore[typeddict-item]
    if data.get("Aggregate") is not None:
        import capo_acm.types.inventory_aggregate

        out["aggregate"] = capo_acm.types.inventory_aggregate.deserialize_aws_json_1_1(
            data["Aggregate"]
        )
    else:
        import typing

        out["aggregate"] = typing.cast(
            "capo_acm.types.inventory_aggregate.InventoryAggregate", ""
        )
    if data.get("Status") is not None:
        import capo_acm.types.inventory_aggregate_status

        out["status"] = (
            capo_acm.types.inventory_aggregate_status.deserialize_aws_json_1_1(
                data["Status"]
            )
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_acm.types.inventory_aggregate_status.InventoryAggregateStatus", ""
        )
    if data.get("UpdatedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["updated_at"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    if data.get("Groups") is not None:
        import capo_acm.types.inventory_aggregate_group_list

        out["groups"] = (
            capo_acm.types.inventory_aggregate_group_list.deserialize_aws_json_1_1(
                data["Groups"]
            )
        )
    if data.get("OtherCount") is not None:
        out["other_count"] = data["OtherCount"]
    if data.get("CertificateTypeGroups") is not None:
        import capo_acm.types.inventory_certificate_type_group_list

        out["certificate_type_groups"] = (
            capo_acm.types.inventory_certificate_type_group_list.deserialize_aws_json_1_1(
                data["CertificateTypeGroups"]
            )
        )
    return out

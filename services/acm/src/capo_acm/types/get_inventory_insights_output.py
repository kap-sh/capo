"""Generated from Smithy shape ``com.amazonaws.acm#GetInventoryInsightsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_acm.types.inventory_aggregate_result_list


class GetInventoryInsightsOutput(TypedDict, closed=True):
    certificate_count: "int"
    """The number of certificates in the organization's inventory."""
    updated_at: NotRequired["datetime.datetime"]
    """When CertificateCount was last recomputed, in UTC. Absent when the organization's counts have not been computed yet."""
    aggregates: (
        "capo_acm.types.inventory_aggregate_result_list.InventoryAggregateResultList"
    )
    """One result for each requested aggregate, in request order."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: GetInventoryInsightsOutput) -> dict:
    out: dict = {}
    out["CertificateCount"] = value["certificate_count"]
    if "updated_at" in value:
        import capo_acm.types._prelude.timestamp

        out["UpdatedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
            value["updated_at"]
        )
    import capo_acm.types.inventory_aggregate_result_list

    out["Aggregates"] = (
        capo_acm.types.inventory_aggregate_result_list.serialize_aws_json_1_1(
            value["aggregates"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> GetInventoryInsightsOutput:
    out: GetInventoryInsightsOutput = {}  # type: ignore[typeddict-item]
    if data.get("CertificateCount") is not None:
        out["certificate_count"] = data["CertificateCount"]
    else:
        out["certificate_count"] = 0
    if data.get("UpdatedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["updated_at"] = capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
            data["UpdatedAt"]
        )
    if data.get("Aggregates") is not None:
        import capo_acm.types.inventory_aggregate_result_list

        out["aggregates"] = (
            capo_acm.types.inventory_aggregate_result_list.deserialize_aws_json_1_1(
                data["Aggregates"]
            )
        )
    else:
        out["aggregates"] = []
    return out

"""Generated from Smithy shape ``com.amazonaws.acm#ListInventoryFindingsOutput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.certificate_health_severity
    import capo_acm.types.inventory_finding_list
    import capo_acm.types.total_count_relation


class ListInventoryFindingsOutput(TypedDict, closed=True):
    findings: "capo_acm.types.inventory_finding_list.InventoryFindingList"
    """The findings on this page. They are sorted by severity, highest first, then by RuleId in alphabetical order, then in an order unique to each finding. A later page can start with findings that changed since the first page was returned. A changed finding that sorts before the position the NextToken records is returned again once, with its new values."""
    highest_finding_severity: (
        "capo_acm.types.certificate_health_severity.CertificateHealthSeverity"
    )
    """The certificate's health, as SearchInventory reports it. It is the highest severity among the certificate's open findings, HEALTHY, or NOT_APPLICABLE. It is NOT_EVALUATED when the certificate's findings have not been evaluated yet."""
    next_token: NotRequired["str"]
    """Pass this value as NextToken to read the next page. Absent on the last page. The token is opaque; do not parse or build one. A later page also returns any finding that changed after the first page was returned."""
    total_count: "int"
    """How many findings match in total, not only on this page. Counted when each page is read, so it can change between pages if the inventory changes."""
    total_count_relation: "capo_acm.types.total_count_relation.TotalCountRelation"
    """Whether TotalCount is exact or a lower bound."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: ListInventoryFindingsOutput) -> dict:
    out: dict = {}
    import capo_acm.types.inventory_finding_list

    out["Findings"] = capo_acm.types.inventory_finding_list.serialize_aws_json_1_1(
        value["findings"]
    )
    import capo_acm.types.certificate_health_severity

    out["HighestFindingSeverity"] = (
        capo_acm.types.certificate_health_severity.serialize_aws_json_1_1(
            value["highest_finding_severity"]
        )
    )
    if "next_token" in value:
        out["NextToken"] = value["next_token"]
    out["TotalCount"] = value["total_count"]
    import capo_acm.types.total_count_relation

    out["TotalCountRelation"] = (
        capo_acm.types.total_count_relation.serialize_aws_json_1_1(
            value["total_count_relation"]
        )
    )
    return out


def deserialize_aws_json_1_1(data: dict) -> ListInventoryFindingsOutput:
    out: ListInventoryFindingsOutput = {}  # type: ignore[typeddict-item]
    if data.get("Findings") is not None:
        import capo_acm.types.inventory_finding_list

        out["findings"] = (
            capo_acm.types.inventory_finding_list.deserialize_aws_json_1_1(
                data["Findings"]
            )
        )
    else:
        out["findings"] = []
    if data.get("HighestFindingSeverity") is not None:
        import capo_acm.types.certificate_health_severity

        out["highest_finding_severity"] = (
            capo_acm.types.certificate_health_severity.deserialize_aws_json_1_1(
                data["HighestFindingSeverity"]
            )
        )
    else:
        import typing

        out["highest_finding_severity"] = typing.cast(
            "capo_acm.types.certificate_health_severity.CertificateHealthSeverity", ""
        )
    if data.get("NextToken") is not None:
        out["next_token"] = data["NextToken"]
    if data.get("TotalCount") is not None:
        out["total_count"] = data["TotalCount"]
    else:
        out["total_count"] = 0
    if data.get("TotalCountRelation") is not None:
        import capo_acm.types.total_count_relation

        out["total_count_relation"] = (
            capo_acm.types.total_count_relation.deserialize_aws_json_1_1(
                data["TotalCountRelation"]
            )
        )
    else:
        import typing

        out["total_count_relation"] = typing.cast(
            "capo_acm.types.total_count_relation.TotalCountRelation", ""
        )
    return out

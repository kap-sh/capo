"""Generated from Smithy shape ``com.amazonaws.acm#InventoryHighestFindingSeverityOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_acm.types.inventory_highest_finding_severity_group_by


class InventoryHighestFindingSeverityOptions(TypedDict, closed=True):
    group_by: NotRequired[
        "capo_acm.types.inventory_highest_finding_severity_group_by.InventoryHighestFindingSeverityGroupBy"
    ]
    """Adds a second breakdown to the result. CERTIFICATE_TYPE returns the severity groups of each certificate type, in CertificateTypeGroups. These come from the same precomputed counts as Groups. The result is FAILED until the organization's per-type counts have first been computed. If you omit it, the result has only the severity groups."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryHighestFindingSeverityOptions) -> dict:
    out: dict = {}
    if "group_by" in value:
        import capo_acm.types.inventory_highest_finding_severity_group_by

        out["GroupBy"] = (
            capo_acm.types.inventory_highest_finding_severity_group_by.serialize_aws_json_1_1(
                value["group_by"]
            )
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryHighestFindingSeverityOptions:
    out: InventoryHighestFindingSeverityOptions = {}  # type: ignore[typeddict-item]
    if data.get("GroupBy") is not None:
        import capo_acm.types.inventory_highest_finding_severity_group_by

        out["group_by"] = (
            capo_acm.types.inventory_highest_finding_severity_group_by.deserialize_aws_json_1_1(
                data["GroupBy"]
            )
        )
    return out

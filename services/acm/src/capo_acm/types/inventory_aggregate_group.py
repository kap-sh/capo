"""Generated from Smithy shape ``com.amazonaws.acm#InventoryAggregateGroup``."""

from typing_extensions import NotRequired, TypedDict


class InventoryAggregateGroup(TypedDict, closed=True):
    value: NotRequired["str"]
    """The group key for a ranked aggregate: - ISSUANCE_TYPE: the IssuanceType value. - REGION: the Region code. - IN_USE: "true" or "false". - KEY_ALGORITHM: the InventoryKeyAlgorithm value. - HIGHEST_FINDING_SEVERITY: the CertificateHealthSeverity value. Absent for EXPIRY_WINDOW. Clients must accept values they do not know. 1 to 256 characters."""
    count: "int"
    """The number of certificates in the group."""
    min_days: NotRequired["int"]
    """Inclusive lower bound, in whole days remaining. Absent on the expired EXPIRY_WINDOW group, which has MaxDays -1."""
    max_days: NotRequired["int"]
    """Inclusive upper bound, in whole days remaining. On the expired EXPIRY_WINDOW group, it is -1. This means the certificate had already expired: its NotAfter is before the result's UpdatedAt. That group has no MinDays. -1 is the only negative value. Absent on the 91 or more group."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryAggregateGroup) -> dict:
    out: dict = {}
    if "value" in value:
        out["Value"] = value["value"]
    out["Count"] = value["count"]
    if "min_days" in value:
        out["MinDays"] = value["min_days"]
    if "max_days" in value:
        out["MaxDays"] = value["max_days"]
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryAggregateGroup:
    out: InventoryAggregateGroup = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    if data.get("Count") is not None:
        out["count"] = data["Count"]
    else:
        out["count"] = 0
    if data.get("MinDays") is not None:
        out["min_days"] = data["MinDays"]
    if data.get("MaxDays") is not None:
        out["max_days"] = data["MaxDays"]
    return out

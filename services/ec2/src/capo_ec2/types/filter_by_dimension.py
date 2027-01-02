"""Generated from Smithy shape ``com.amazonaws.ec2#FilterByDimension``."""

from typing import Literal, TypeAlias

FilterByDimension: TypeAlias = Literal[
    "resource-region",
    "availability-zone-id",
    "account-id",
    "account-name",
    "instance-family",
    "instance-type",
    "instance-platform",
    "reservation-arn",
    "reservation-id",
    "reservation-type",
    "reservation-create-timestamp",
    "reservation-start-timestamp",
    "reservation-end-timestamp",
    "reservation-end-date-type",
    "tenancy",
    "reservation-state",
    "reservation-instance-match-criteria",
    "reservation-unused-financial-owner",
]


# --- ec2Query ser/de ---
def _to_ec2_query_text(value: FilterByDimension) -> str:
    return value


def _serialize_ec2_query(
    value: FilterByDimension, pairs: list[tuple[str, str]], prefix: str
) -> None:
    pairs.append((prefix, _to_ec2_query_text(value)))

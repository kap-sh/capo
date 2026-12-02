"""Generated from Smithy shape ``com.amazonaws.acm#DomainPredicate``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_acm.types.domain_match
    import capo_acm.types.inventory_domain_name


class DomainPredicate(TypedDict, closed=True):
    value: "capo_acm.types.inventory_domain_name.InventoryDomainName"
    """The domain name, 1 to 253 characters. For CONTAINS, part of a name, 3 to 253 characters: letters, digits, hyphens, and dots, optionally after a leading `*.`."""
    match: "capo_acm.types.domain_match.DomainMatch"
    """How to match the domain name."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: DomainPredicate) -> dict:
    out: dict = {}
    out["Value"] = value["value"]
    import capo_acm.types.domain_match

    out["Match"] = capo_acm.types.domain_match.serialize_aws_json_1_1(value["match"])
    return out


def deserialize_aws_json_1_1(data: dict) -> DomainPredicate:
    out: DomainPredicate = {}  # type: ignore[typeddict-item]
    if data.get("Value") is not None:
        out["value"] = data["Value"]
    else:
        out["value"] = ""
    if data.get("Match") is not None:
        import capo_acm.types.domain_match

        out["match"] = capo_acm.types.domain_match.deserialize_aws_json_1_1(
            data["Match"]
        )
    else:
        import typing

        out["match"] = typing.cast("capo_acm.types.domain_match.DomainMatch", "")
    return out

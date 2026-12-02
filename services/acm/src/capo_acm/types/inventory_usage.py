"""Generated from Smithy shape ``com.amazonaws.acm#InventoryUsage``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_acm.types.account_id
    import capo_acm.types.agent_usage_detail
    import capo_acm.types.content_hash_identifier
    import capo_acm.types.region
    import capo_acm.types.usage_target


class InventoryUsage(TypedDict, closed=True):
    certificate_identifier: (
        "capo_acm.types.content_hash_identifier.ContentHashIdentifier"
    )
    """The identifier of the certificate in use."""
    target: "capo_acm.types.usage_target.UsageTarget"
    """Where the certificate is used."""
    last_observed_at: "datetime.datetime"
    """When the certificate was last observed at the target, to the second."""
    account_id: NotRequired["capo_acm.types.account_id.AccountId"]
    """The account that holds the target. Absent when it is not known."""
    region: NotRequired["capo_acm.types.region.Region"]
    """The Region of the target. Absent for a global resource, such as an Amazon CloudFront distribution, and when it is not known."""
    agent_reported: NotRequired["capo_acm.types.agent_usage_detail.AgentUsageDetail"]
    """Detail about a usage that a provider reported. Absent for a usage that AWS Certificate Manager (ACM) reports."""


# --- awsJson1_1 ser/de ---
def serialize_aws_json_1_1(value: InventoryUsage) -> dict:
    out: dict = {}
    out["CertificateIdentifier"] = value["certificate_identifier"]
    import capo_acm.types.usage_target

    out["Target"] = capo_acm.types.usage_target.serialize_aws_json_1_1(value["target"])
    import capo_acm.types._prelude.timestamp

    out["LastObservedAt"] = capo_acm.types._prelude.timestamp.serialize_aws_json_1_1(
        value["last_observed_at"]
    )
    if "account_id" in value:
        out["AccountId"] = value["account_id"]
    if "region" in value:
        out["Region"] = value["region"]
    if "agent_reported" in value:
        import capo_acm.types.agent_usage_detail

        out["AgentReported"] = capo_acm.types.agent_usage_detail.serialize_aws_json_1_1(
            value["agent_reported"]
        )
    return out


def deserialize_aws_json_1_1(data: dict) -> InventoryUsage:
    out: InventoryUsage = {}  # type: ignore[typeddict-item]
    if data.get("CertificateIdentifier") is not None:
        out["certificate_identifier"] = data["CertificateIdentifier"]
    else:
        out["certificate_identifier"] = ""
    if data.get("Target") is not None:
        import capo_acm.types.usage_target

        out["target"] = capo_acm.types.usage_target.deserialize_aws_json_1_1(
            data["Target"]
        )
    else:
        out["target"] = {"$unknown": {"name": ""}}
    if data.get("LastObservedAt") is not None:
        import capo_acm.types._prelude.timestamp

        out["last_observed_at"] = (
            capo_acm.types._prelude.timestamp.deserialize_aws_json_1_1(
                data["LastObservedAt"]
            )
        )
    else:
        import datetime

        out["last_observed_at"] = datetime.datetime.fromtimestamp(
            0, tz=datetime.timezone.utc
        )
    if data.get("AccountId") is not None:
        out["account_id"] = data["AccountId"]
    if data.get("Region") is not None:
        out["region"] = data["Region"]
    if data.get("AgentReported") is not None:
        import capo_acm.types.agent_usage_detail

        out["agent_reported"] = (
            capo_acm.types.agent_usage_detail.deserialize_aws_json_1_1(
                data["AgentReported"]
            )
        )
    return out

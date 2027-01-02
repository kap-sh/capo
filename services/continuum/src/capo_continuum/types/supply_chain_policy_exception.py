"""Generated from Smithy shape ``com.amazonaws.continuum#SupplyChainPolicyException``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_continuum.errors import DeserializationError

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.exception_name
    import capo_continuum.types.justification
    import capo_continuum.types.package_identity
    import capo_continuum.types.policy_reference_arn
    import capo_continuum.types.rule_id_list


class SupplyChainPolicyException(TypedDict, closed=True):
    name: "capo_continuum.types.exception_name.ExceptionName"
    """<p>Customer-chosen display name.</p>"""
    policy_arn: "capo_continuum.types.policy_reference_arn.PolicyReferenceArn"
    """<p>The ARN of the policy that the exception applies to, either a customer-managed or a service-managed policy in the same account and Region.</p>"""
    rule_ids: "capo_continuum.types.rule_id_list.RuleIdList"
    """<p>The IDs of the rules in that policy to suppress.</p>"""
    package: "capo_continuum.types.package_identity.PackageIdentity"
    """<p>The package that the exception applies to. Rules are suppressed only for packages that match this identity.</p>"""
    justification: "capo_continuum.types.justification.Justification"
    """<p>Why the exception is needed.</p>"""
    expires_at: "datetime.datetime"
    """<p>Must be in the future and no later than 365 days after the exception was originally created.</p>"""


# --- restJson1 ser/de ---
def _serialize_json(value: SupplyChainPolicyException) -> dict:
    out: dict = {}
    out["name"] = value["name"]
    out["policyArn"] = value["policy_arn"]
    import capo_continuum.types.rule_id_list

    out["ruleIds"] = capo_continuum.types.rule_id_list._serialize_json(
        value["rule_ids"]
    )
    import capo_continuum.types.package_identity

    out["package"] = capo_continuum.types.package_identity._serialize_json(
        value["package"]
    )
    out["justification"] = value["justification"]
    import capo_continuum._protocol.serialize

    out["expiresAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["expires_at"]
    )
    return out


def _deserialize_json(data: dict) -> SupplyChainPolicyException:
    out: SupplyChainPolicyException = {}  # type: ignore[typeddict-item]
    if data.get("name") is not None:
        out["name"] = data["name"]
    else:
        out["name"] = ""
    if data.get("policyArn") is not None:
        out["policy_arn"] = data["policyArn"]
    else:
        out["policy_arn"] = ""
    if data.get("ruleIds") is not None:
        import capo_continuum.types.rule_id_list

        out["rule_ids"] = capo_continuum.types.rule_id_list._deserialize_json(
            data["ruleIds"]
        )
    else:
        out["rule_ids"] = []
    if data.get("package") is not None:
        import capo_continuum.types.package_identity

        out["package"] = capo_continuum.types.package_identity._deserialize_json(
            data["package"]
        )
    else:
        raise DeserializationError("SupplyChainPolicyException.package required")
    if data.get("justification") is not None:
        out["justification"] = data["justification"]
    else:
        out["justification"] = ""
    if data.get("expiresAt") is not None:
        import datetime

        out["expires_at"] = datetime.datetime.fromisoformat(
            data["expiresAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["expires_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out

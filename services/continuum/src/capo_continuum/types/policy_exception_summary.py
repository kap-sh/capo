"""Generated from Smithy shape ``com.amazonaws.continuum#PolicyExceptionSummary``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_continuum.types.exception_name
    import capo_continuum.types.exception_status
    import capo_continuum.types.policy_exception_arn
    import capo_continuum.types.policy_exception_id
    import capo_continuum.types.policy_reference_arn
    import capo_continuum.types.rule_id_list


class PolicyExceptionSummary(TypedDict, closed=True):
    id: "capo_continuum.types.policy_exception_id.PolicyExceptionId"
    """<p>The ID of the policy exception.</p>"""
    arn: "capo_continuum.types.policy_exception_arn.PolicyExceptionArn"
    """<p>The ARN of the policy exception.</p>"""
    name: "capo_continuum.types.exception_name.ExceptionName"
    """<p>The display name of the policy exception.</p>"""
    policy_arn: "capo_continuum.types.policy_reference_arn.PolicyReferenceArn"
    """<p>The ARN of the policy that the exception applies to.</p>"""
    rule_ids: "capo_continuum.types.rule_id_list.RuleIdList"
    """<p>The IDs of the rules that the exception suppresses.</p>"""
    status: "capo_continuum.types.exception_status.ExceptionStatus"
    """<p>Computed from expiresAt at read time.</p>"""
    expires_at: "datetime.datetime"
    """<p>The time the policy exception expires.</p>"""
    created_at: "datetime.datetime"
    """<p>The time the policy exception was created.</p>"""
    updated_at: "datetime.datetime"
    """<p>The time the policy exception was last updated.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: PolicyExceptionSummary) -> dict:
    out: dict = {}
    out["id"] = value["id"]
    out["arn"] = value["arn"]
    out["name"] = value["name"]
    out["policyArn"] = value["policy_arn"]
    import capo_continuum.types.rule_id_list

    out["ruleIds"] = capo_continuum.types.rule_id_list.serialize_json(value["rule_ids"])
    import capo_continuum.types.exception_status

    out["status"] = capo_continuum.types.exception_status.serialize_json(
        value["status"]
    )
    import capo_continuum._protocol.serialize

    out["expiresAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["expires_at"]
    )
    import capo_continuum._protocol.serialize

    out["createdAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["created_at"]
    )
    import capo_continuum._protocol.serialize

    out["updatedAt"] = capo_continuum._protocol.serialize.fmt_date_time(
        value["updated_at"]
    )
    return out


def deserialize_json(data: dict) -> PolicyExceptionSummary:
    out: PolicyExceptionSummary = {}  # type: ignore[typeddict-item]
    if data.get("id") is not None:
        out["id"] = data["id"]
    else:
        out["id"] = ""
    if data.get("arn") is not None:
        out["arn"] = data["arn"]
    else:
        out["arn"] = ""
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

        out["rule_ids"] = capo_continuum.types.rule_id_list.deserialize_json(
            data["ruleIds"]
        )
    else:
        out["rule_ids"] = []
    if data.get("status") is not None:
        import capo_continuum.types.exception_status

        out["status"] = capo_continuum.types.exception_status.deserialize_json(
            data["status"]
        )
    else:
        import typing

        out["status"] = typing.cast(
            "capo_continuum.types.exception_status.ExceptionStatus", ""
        )
    if data.get("expiresAt") is not None:
        import datetime

        out["expires_at"] = datetime.datetime.fromisoformat(
            data["expiresAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["expires_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("createdAt") is not None:
        import datetime

        out["created_at"] = datetime.datetime.fromisoformat(
            data["createdAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["created_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    if data.get("updatedAt") is not None:
        import datetime

        out["updated_at"] = datetime.datetime.fromisoformat(
            data["updatedAt"].replace("Z", "+00:00")
        )
    else:
        import datetime

        out["updated_at"] = datetime.datetime.fromtimestamp(0, tz=datetime.timezone.utc)
    return out

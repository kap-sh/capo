"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#EngagementContextPayload``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_selling.errors import DeserializationError, SerializationError
from capo_partnercentral_selling.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.customer_account_context
    import capo_partnercentral_selling.types.customer_projects_context
    import capo_partnercentral_selling.types.lead_context
    import capo_partnercentral_selling.types.prospecting_result


class EngagementContextPayloadCustomerProjectMember(TypedDict, closed=True):
    CustomerProject: "capo_partnercentral_selling.types.customer_projects_context.CustomerProjectsContext"


class EngagementContextPayloadLeadMember(TypedDict, closed=True):
    Lead: "capo_partnercentral_selling.types.lead_context.LeadContext"


class EngagementContextPayloadProspectingResultMember(TypedDict, closed=True):
    ProspectingResult: (
        "capo_partnercentral_selling.types.prospecting_result.ProspectingResult"
    )


class EngagementContextPayloadCustomerAccountMember(TypedDict, closed=True):
    CustomerAccount: "capo_partnercentral_selling.types.customer_account_context.CustomerAccountContext"


EngagementContextPayload: TypeAlias = (
    EngagementContextPayloadCustomerProjectMember
    | EngagementContextPayloadLeadMember
    | EngagementContextPayloadProspectingResultMember
    | EngagementContextPayloadCustomerAccountMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: EngagementContextPayload) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"EngagementContextPayload: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "CustomerProject" in value:
        import capo_partnercentral_selling.types.customer_projects_context

        return {
            "CustomerProject": capo_partnercentral_selling.types.customer_projects_context._serialize_aws_json_1_0(
                value["CustomerProject"]
            )
        }
    elif "Lead" in value:
        import capo_partnercentral_selling.types.lead_context

        return {
            "Lead": capo_partnercentral_selling.types.lead_context._serialize_aws_json_1_0(
                value["Lead"]
            )
        }
    elif "ProspectingResult" in value:
        import capo_partnercentral_selling.types.prospecting_result

        return {
            "ProspectingResult": capo_partnercentral_selling.types.prospecting_result._serialize_aws_json_1_0(
                value["ProspectingResult"]
            )
        }
    elif "CustomerAccount" in value:
        import capo_partnercentral_selling.types.customer_account_context

        return {
            "CustomerAccount": capo_partnercentral_selling.types.customer_account_context._serialize_aws_json_1_0(
                value["CustomerAccount"]
            )
        }
    else:
        raise SerializationError("EngagementContextPayload: no variant present")


def _deserialize_aws_json_1_0(data: dict) -> EngagementContextPayload:
    if data.get("CustomerProject") is not None:
        import capo_partnercentral_selling.types.customer_projects_context

        return {
            "CustomerProject": capo_partnercentral_selling.types.customer_projects_context._deserialize_aws_json_1_0(
                data["CustomerProject"]
            )
        }
    elif data.get("Lead") is not None:
        import capo_partnercentral_selling.types.lead_context

        return {
            "Lead": capo_partnercentral_selling.types.lead_context._deserialize_aws_json_1_0(
                data["Lead"]
            )
        }
    elif data.get("ProspectingResult") is not None:
        import capo_partnercentral_selling.types.prospecting_result

        return {
            "ProspectingResult": capo_partnercentral_selling.types.prospecting_result._deserialize_aws_json_1_0(
                data["ProspectingResult"]
            )
        }
    elif data.get("CustomerAccount") is not None:
        import capo_partnercentral_selling.types.customer_account_context

        return {
            "CustomerAccount": capo_partnercentral_selling.types.customer_account_context._deserialize_aws_json_1_0(
                data["CustomerAccount"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError(
            "EngagementContextPayload: no recognized variant key"
        )


def _redact_sensitive(value: EngagementContextPayload) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "CustomerProject" in value:
        import capo_partnercentral_selling.types.customer_projects_context

        out["CustomerProject"] = (
            capo_partnercentral_selling.types.customer_projects_context._redact_sensitive(
                value["CustomerProject"]
            )
        )
    if "Lead" in value:
        import capo_partnercentral_selling.types.lead_context

        out["Lead"] = capo_partnercentral_selling.types.lead_context._redact_sensitive(
            value["Lead"]
        )
    if "ProspectingResult" in value:
        import capo_partnercentral_selling.types.prospecting_result

        out["ProspectingResult"] = (
            capo_partnercentral_selling.types.prospecting_result._redact_sensitive(
                value["ProspectingResult"]
            )
        )
    if "CustomerAccount" in value:
        import capo_partnercentral_selling.types.customer_account_context

        out["CustomerAccount"] = (
            capo_partnercentral_selling.types.customer_account_context._redact_sensitive(
                value["CustomerAccount"]
            )
        )
    return out

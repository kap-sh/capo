"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#UpdateEngagementContextPayload``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_partnercentral_selling.errors import SerializationError
from capo_partnercentral_selling.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.customer_projects_context
    import capo_partnercentral_selling.types.prospecting_result
    import capo_partnercentral_selling.types.update_lead_context


class UpdateEngagementContextPayloadLeadMember(TypedDict, closed=True):
    Lead: "capo_partnercentral_selling.types.update_lead_context.UpdateLeadContext"


class UpdateEngagementContextPayloadCustomerProjectMember(TypedDict, closed=True):
    CustomerProject: "capo_partnercentral_selling.types.customer_projects_context.CustomerProjectsContext"


class UpdateEngagementContextPayloadProspectingResultMember(TypedDict, closed=True):
    ProspectingResult: (
        "capo_partnercentral_selling.types.prospecting_result.ProspectingResult"
    )


UpdateEngagementContextPayload: TypeAlias = (
    UpdateEngagementContextPayloadLeadMember
    | UpdateEngagementContextPayloadCustomerProjectMember
    | UpdateEngagementContextPayloadProspectingResultMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: UpdateEngagementContextPayload) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"UpdateEngagementContextPayload: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Lead" in value:
        import capo_partnercentral_selling.types.update_lead_context

        return {
            "Lead": capo_partnercentral_selling.types.update_lead_context._serialize_aws_json_1_0(
                value["Lead"]
            )
        }
    elif "CustomerProject" in value:
        import capo_partnercentral_selling.types.customer_projects_context

        return {
            "CustomerProject": capo_partnercentral_selling.types.customer_projects_context._serialize_aws_json_1_0(
                value["CustomerProject"]
            )
        }
    elif "ProspectingResult" in value:
        import capo_partnercentral_selling.types.prospecting_result

        return {
            "ProspectingResult": capo_partnercentral_selling.types.prospecting_result._serialize_aws_json_1_0(
                value["ProspectingResult"]
            )
        }
    else:
        raise SerializationError("UpdateEngagementContextPayload: no variant present")


def _redact_sensitive(value: UpdateEngagementContextPayload) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "Lead" in value:
        import capo_partnercentral_selling.types.update_lead_context

        out["Lead"] = (
            capo_partnercentral_selling.types.update_lead_context._redact_sensitive(
                value["Lead"]
            )
        )
    if "CustomerProject" in value:
        import capo_partnercentral_selling.types.customer_projects_context

        out["CustomerProject"] = (
            capo_partnercentral_selling.types.customer_projects_context._redact_sensitive(
                value["CustomerProject"]
            )
        )
    if "ProspectingResult" in value:
        import capo_partnercentral_selling.types.prospecting_result

        out["ProspectingResult"] = (
            capo_partnercentral_selling.types.prospecting_result._redact_sensitive(
                value["ProspectingResult"]
            )
        )
    return out

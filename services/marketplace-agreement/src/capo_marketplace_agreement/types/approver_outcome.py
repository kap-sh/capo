"""Generated from Smithy shape ``com.amazonaws.marketplaceagreement#ApproverOutcome``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_agreement.errors import DeserializationError
from capo_marketplace_agreement.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_agreement.types.aws_organization_approver_outcome
    import capo_marketplace_agreement.types.email_approver_outcome
    import capo_marketplace_agreement.types.procurement_tool_approver_outcome


class ApproverOutcomeEmailApproverOutcomeMember(TypedDict, closed=True):
    emailApproverOutcome: (
        "capo_marketplace_agreement.types.email_approver_outcome.EmailApproverOutcome"
    )


class ApproverOutcomeProcurementToolApproverOutcomeMember(TypedDict, closed=True):
    procurementToolApproverOutcome: "capo_marketplace_agreement.types.procurement_tool_approver_outcome.ProcurementToolApproverOutcome"


class ApproverOutcomeAwsOrganizationApproverOutcomeMember(TypedDict, closed=True):
    awsOrganizationApproverOutcome: "capo_marketplace_agreement.types.aws_organization_approver_outcome.AwsOrganizationApproverOutcome"


ApproverOutcome: TypeAlias = (
    ApproverOutcomeEmailApproverOutcomeMember
    | ApproverOutcomeProcurementToolApproverOutcomeMember
    | ApproverOutcomeAwsOrganizationApproverOutcomeMember
    | UnknownUnionMember
)


# --- awsJson1_0 ser/de ---
def _deserialize_aws_json_1_0(data: dict) -> ApproverOutcome:
    if data.get("emailApproverOutcome") is not None:
        import capo_marketplace_agreement.types.email_approver_outcome

        return {
            "emailApproverOutcome": capo_marketplace_agreement.types.email_approver_outcome._deserialize_aws_json_1_0(
                data["emailApproverOutcome"]
            )
        }
    elif data.get("procurementToolApproverOutcome") is not None:
        import capo_marketplace_agreement.types.procurement_tool_approver_outcome

        return {
            "procurementToolApproverOutcome": capo_marketplace_agreement.types.procurement_tool_approver_outcome._deserialize_aws_json_1_0(
                data["procurementToolApproverOutcome"]
            )
        }
    elif data.get("awsOrganizationApproverOutcome") is not None:
        import capo_marketplace_agreement.types.aws_organization_approver_outcome

        return {
            "awsOrganizationApproverOutcome": capo_marketplace_agreement.types.aws_organization_approver_outcome._deserialize_aws_json_1_0(
                data["awsOrganizationApproverOutcome"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ApproverOutcome: no recognized variant key")


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ApproverOutcome:
    if data.get("emailApproverOutcome") is not None:
        import capo_marketplace_agreement.types.email_approver_outcome

        return {
            "emailApproverOutcome": capo_marketplace_agreement.types.email_approver_outcome._deserialize_cbor(
                data["emailApproverOutcome"]
            )
        }
    elif data.get("procurementToolApproverOutcome") is not None:
        import capo_marketplace_agreement.types.procurement_tool_approver_outcome

        return {
            "procurementToolApproverOutcome": capo_marketplace_agreement.types.procurement_tool_approver_outcome._deserialize_cbor(
                data["procurementToolApproverOutcome"]
            )
        }
    elif data.get("awsOrganizationApproverOutcome") is not None:
        import capo_marketplace_agreement.types.aws_organization_approver_outcome

        return {
            "awsOrganizationApproverOutcome": capo_marketplace_agreement.types.aws_organization_approver_outcome._deserialize_cbor(
                data["awsOrganizationApproverOutcome"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ApproverOutcome: no recognized variant key")


def _redact_sensitive(value: ApproverOutcome) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "emailApproverOutcome" in value:
        import capo_marketplace_agreement.types.email_approver_outcome

        out["emailApproverOutcome"] = (
            capo_marketplace_agreement.types.email_approver_outcome._redact_sensitive(
                value["emailApproverOutcome"]
            )
        )
    if "procurementToolApproverOutcome" in value:
        import capo_marketplace_agreement.types.procurement_tool_approver_outcome

        out["procurementToolApproverOutcome"] = (
            capo_marketplace_agreement.types.procurement_tool_approver_outcome._redact_sensitive(
                value["procurementToolApproverOutcome"]
            )
        )
    if "awsOrganizationApproverOutcome" in value:
        import capo_marketplace_agreement.types.aws_organization_approver_outcome

        out["awsOrganizationApproverOutcome"] = (
            capo_marketplace_agreement.types.aws_organization_approver_outcome._redact_sensitive(
                value["awsOrganizationApproverOutcome"]
            )
        )
    return out

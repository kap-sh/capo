"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#PutOrganizationEnrollmentConfigurationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.client_token
    import capo_compute_optimizer_automation.types.organization_rule_mode
    import capo_compute_optimizer_automation.types.organization_target


class PutOrganizationEnrollmentConfigurationRequest(TypedDict, closed=True):
    target: (
        "capo_compute_optimizer_automation.types.organization_target.OrganizationTarget"
    )
    """<p> The account, organizational unit (OU), or organization root on which to create or update the organization enrollment configuration. You can't specify the management account. </p>"""
    organization_rule_mode: NotRequired[
        "capo_compute_optimizer_automation.types.organization_rule_mode.OrganizationRuleMode"
    ]
    """<p> The organization rule mode to set on the target. An organization enrollment configuration with either <code>AnyAllowed</code> or <code>NoneAllowed</code> enables Automation for affected member accounts. <code>AnyAllowed</code> permits organization rules to apply to those accounts, while <code>NoneAllowed</code> doesn't. </p>"""
    client_token: NotRequired[
        "capo_compute_optimizer_automation.types.client_token.ClientToken"
    ]
    """<p> A unique identifier to ensure idempotency of the request. </p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(
    value: PutOrganizationEnrollmentConfigurationRequest,
) -> dict:
    out: dict = {}
    import capo_compute_optimizer_automation.types.organization_target

    out["target"] = (
        capo_compute_optimizer_automation.types.organization_target.serialize_aws_json_1_0(
            value["target"]
        )
    )
    if "organization_rule_mode" in value:
        import capo_compute_optimizer_automation.types.organization_rule_mode

        out["organizationRuleMode"] = (
            capo_compute_optimizer_automation.types.organization_rule_mode.serialize_aws_json_1_0(
                value["organization_rule_mode"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_aws_json_1_0(
    data: dict,
) -> PutOrganizationEnrollmentConfigurationRequest:
    out: PutOrganizationEnrollmentConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("target") is not None:
        import capo_compute_optimizer_automation.types.organization_target

        out["target"] = (
            capo_compute_optimizer_automation.types.organization_target.deserialize_aws_json_1_0(
                data["target"]
            )
        )
    else:
        out["target"] = {"$unknown": {"name": ""}}
    if data.get("organizationRuleMode") is not None:
        import capo_compute_optimizer_automation.types.organization_rule_mode

        out["organization_rule_mode"] = (
            capo_compute_optimizer_automation.types.organization_rule_mode.deserialize_aws_json_1_0(
                data["organizationRuleMode"]
            )
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PutOrganizationEnrollmentConfigurationRequest) -> dict:
    out: dict = {}
    import capo_compute_optimizer_automation.types.organization_target

    out["target"] = (
        capo_compute_optimizer_automation.types.organization_target.serialize_cbor(
            value["target"]
        )
    )
    if "organization_rule_mode" in value:
        import capo_compute_optimizer_automation.types.organization_rule_mode

        out["organizationRuleMode"] = (
            capo_compute_optimizer_automation.types.organization_rule_mode.serialize_cbor(
                value["organization_rule_mode"]
            )
        )
    if "client_token" in value:
        out["clientToken"] = value["client_token"]
    return out


def deserialize_cbor(data: dict) -> PutOrganizationEnrollmentConfigurationRequest:
    out: PutOrganizationEnrollmentConfigurationRequest = {}  # type: ignore[typeddict-item]
    if data.get("target") is not None:
        import capo_compute_optimizer_automation.types.organization_target

        out["target"] = (
            capo_compute_optimizer_automation.types.organization_target.deserialize_cbor(
                data["target"]
            )
        )
    else:
        out["target"] = {"$unknown": {"name": ""}}
    if data.get("organizationRuleMode") is not None:
        import capo_compute_optimizer_automation.types.organization_rule_mode

        out["organization_rule_mode"] = (
            capo_compute_optimizer_automation.types.organization_rule_mode.deserialize_cbor(
                data["organizationRuleMode"]
            )
        )
    if data.get("clientToken") is not None:
        out["client_token"] = data["clientToken"]
    return out

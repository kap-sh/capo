"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationEnrollmentConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.organization_rule_mode
    import capo_compute_optimizer_automation.types.organization_target_type


class OrganizationEnrollmentConfiguration(TypedDict, closed=True):
    target_id: "str"
    """<p>The ID of the account, organizational unit (OU), or organization root on which the configuration is stored.</p>"""
    target_type: "capo_compute_optimizer_automation.types.organization_target_type.OrganizationTargetType"
    """<p>The type of target on which the configuration is stored.</p>"""
    organization_rule_mode: NotRequired[
        "capo_compute_optimizer_automation.types.organization_rule_mode.OrganizationRuleMode"
    ]
    """<p>The organization rule mode set on the target by the organization enrollment configuration.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OrganizationEnrollmentConfiguration) -> dict:
    out: dict = {}
    out["targetId"] = value["target_id"]
    import capo_compute_optimizer_automation.types.organization_target_type

    out["targetType"] = (
        capo_compute_optimizer_automation.types.organization_target_type.serialize_aws_json_1_0(
            value["target_type"]
        )
    )
    if "organization_rule_mode" in value:
        import capo_compute_optimizer_automation.types.organization_rule_mode

        out["organizationRuleMode"] = (
            capo_compute_optimizer_automation.types.organization_rule_mode.serialize_aws_json_1_0(
                value["organization_rule_mode"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> OrganizationEnrollmentConfiguration:
    out: OrganizationEnrollmentConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("targetId") is not None:
        out["target_id"] = data["targetId"]
    else:
        out["target_id"] = ""
    if data.get("targetType") is not None:
        import capo_compute_optimizer_automation.types.organization_target_type

        out["target_type"] = (
            capo_compute_optimizer_automation.types.organization_target_type.deserialize_aws_json_1_0(
                data["targetType"]
            )
        )
    else:
        import typing

        out["target_type"] = typing.cast(
            "capo_compute_optimizer_automation.types.organization_target_type.OrganizationTargetType",
            "",
        )
    if data.get("organizationRuleMode") is not None:
        import capo_compute_optimizer_automation.types.organization_rule_mode

        out["organization_rule_mode"] = (
            capo_compute_optimizer_automation.types.organization_rule_mode.deserialize_aws_json_1_0(
                data["organizationRuleMode"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OrganizationEnrollmentConfiguration) -> dict:
    out: dict = {}
    out["targetId"] = value["target_id"]
    import capo_compute_optimizer_automation.types.organization_target_type

    out["targetType"] = (
        capo_compute_optimizer_automation.types.organization_target_type.serialize_cbor(
            value["target_type"]
        )
    )
    if "organization_rule_mode" in value:
        import capo_compute_optimizer_automation.types.organization_rule_mode

        out["organizationRuleMode"] = (
            capo_compute_optimizer_automation.types.organization_rule_mode.serialize_cbor(
                value["organization_rule_mode"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> OrganizationEnrollmentConfiguration:
    out: OrganizationEnrollmentConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("targetId") is not None:
        out["target_id"] = data["targetId"]
    else:
        out["target_id"] = ""
    if data.get("targetType") is not None:
        import capo_compute_optimizer_automation.types.organization_target_type

        out["target_type"] = (
            capo_compute_optimizer_automation.types.organization_target_type.deserialize_cbor(
                data["targetType"]
            )
        )
    else:
        import typing

        out["target_type"] = typing.cast(
            "capo_compute_optimizer_automation.types.organization_target_type.OrganizationTargetType",
            "",
        )
    if data.get("organizationRuleMode") is not None:
        import capo_compute_optimizer_automation.types.organization_rule_mode

        out["organization_rule_mode"] = (
            capo_compute_optimizer_automation.types.organization_rule_mode.deserialize_cbor(
                data["organizationRuleMode"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationalUnitInfo``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

from capo_compute_optimizer_automation.errors import DeserializationError

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.auto_enroll_member_accounts
    import capo_compute_optimizer_automation.types.organization_rule_mode
    import capo_compute_optimizer_automation.types.organization_rule_mode_source
    import capo_compute_optimizer_automation.types.organizational_unit_id


class OrganizationalUnitInfo(TypedDict, closed=True):
    organizational_unit_id: "capo_compute_optimizer_automation.types.organizational_unit_id.OrganizationalUnitId"
    """<p>The ID of the organizational unit (OU) or organization root.</p>"""
    auto_enroll_member_accounts: "capo_compute_optimizer_automation.types.auto_enroll_member_accounts.AutoEnrollMemberAccounts"
    """<p>Whether an applicable organization enrollment configuration enables Automation for eligible member accounts beneath the organizational unit (OU) or organization root.</p> <ul> <li> <p> <code>All</code> - An organization enrollment configuration applies and enables Automation for affected member accounts, including accounts that join later. This value applies to configurations with either <code>AnyAllowed</code> or <code>NoneAllowed</code>.</p> </li> <li> <p> <code>None</code> - No organization enrollment configuration applies, so Automation isn't enabled by an organization enrollment configuration.</p> </li> </ul>"""
    organization_rule_mode: "capo_compute_optimizer_automation.types.organization_rule_mode.OrganizationRuleMode"
    """<p>The effective organization rule mode for the organizational unit or organization root.</p>"""
    organization_rule_mode_source: "capo_compute_optimizer_automation.types.organization_rule_mode_source.OrganizationRuleModeSource"
    """<p>Information about the source of the effective organization rule mode.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OrganizationalUnitInfo) -> dict:
    out: dict = {}
    out["organizationalUnitId"] = value["organizational_unit_id"]
    import capo_compute_optimizer_automation.types.auto_enroll_member_accounts

    out["autoEnrollMemberAccounts"] = (
        capo_compute_optimizer_automation.types.auto_enroll_member_accounts.serialize_aws_json_1_0(
            value["auto_enroll_member_accounts"]
        )
    )
    import capo_compute_optimizer_automation.types.organization_rule_mode

    out["organizationRuleMode"] = (
        capo_compute_optimizer_automation.types.organization_rule_mode.serialize_aws_json_1_0(
            value["organization_rule_mode"]
        )
    )
    import capo_compute_optimizer_automation.types.organization_rule_mode_source

    out["organizationRuleModeSource"] = (
        capo_compute_optimizer_automation.types.organization_rule_mode_source.serialize_aws_json_1_0(
            value["organization_rule_mode_source"]
        )
    )
    return out


def deserialize_aws_json_1_0(data: dict) -> OrganizationalUnitInfo:
    out: OrganizationalUnitInfo = {}  # type: ignore[typeddict-item]
    if data.get("organizationalUnitId") is not None:
        out["organizational_unit_id"] = data["organizationalUnitId"]
    else:
        out["organizational_unit_id"] = ""
    if data.get("autoEnrollMemberAccounts") is not None:
        import capo_compute_optimizer_automation.types.auto_enroll_member_accounts

        out["auto_enroll_member_accounts"] = (
            capo_compute_optimizer_automation.types.auto_enroll_member_accounts.deserialize_aws_json_1_0(
                data["autoEnrollMemberAccounts"]
            )
        )
    else:
        import typing

        out["auto_enroll_member_accounts"] = typing.cast(
            "capo_compute_optimizer_automation.types.auto_enroll_member_accounts.AutoEnrollMemberAccounts",
            "",
        )
    if data.get("organizationRuleMode") is not None:
        import capo_compute_optimizer_automation.types.organization_rule_mode

        out["organization_rule_mode"] = (
            capo_compute_optimizer_automation.types.organization_rule_mode.deserialize_aws_json_1_0(
                data["organizationRuleMode"]
            )
        )
    else:
        import typing

        out["organization_rule_mode"] = typing.cast(
            "capo_compute_optimizer_automation.types.organization_rule_mode.OrganizationRuleMode",
            "",
        )
    if data.get("organizationRuleModeSource") is not None:
        import capo_compute_optimizer_automation.types.organization_rule_mode_source

        out["organization_rule_mode_source"] = (
            capo_compute_optimizer_automation.types.organization_rule_mode_source.deserialize_aws_json_1_0(
                data["organizationRuleModeSource"]
            )
        )
    else:
        raise DeserializationError(
            "OrganizationalUnitInfo.organization_rule_mode_source required"
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OrganizationalUnitInfo) -> dict:
    out: dict = {}
    out["organizationalUnitId"] = value["organizational_unit_id"]
    import capo_compute_optimizer_automation.types.auto_enroll_member_accounts

    out["autoEnrollMemberAccounts"] = (
        capo_compute_optimizer_automation.types.auto_enroll_member_accounts.serialize_cbor(
            value["auto_enroll_member_accounts"]
        )
    )
    import capo_compute_optimizer_automation.types.organization_rule_mode

    out["organizationRuleMode"] = (
        capo_compute_optimizer_automation.types.organization_rule_mode.serialize_cbor(
            value["organization_rule_mode"]
        )
    )
    import capo_compute_optimizer_automation.types.organization_rule_mode_source

    out["organizationRuleModeSource"] = (
        capo_compute_optimizer_automation.types.organization_rule_mode_source.serialize_cbor(
            value["organization_rule_mode_source"]
        )
    )
    return out


def deserialize_cbor(data: dict) -> OrganizationalUnitInfo:
    out: OrganizationalUnitInfo = {}  # type: ignore[typeddict-item]
    if data.get("organizationalUnitId") is not None:
        out["organizational_unit_id"] = data["organizationalUnitId"]
    else:
        out["organizational_unit_id"] = ""
    if data.get("autoEnrollMemberAccounts") is not None:
        import capo_compute_optimizer_automation.types.auto_enroll_member_accounts

        out["auto_enroll_member_accounts"] = (
            capo_compute_optimizer_automation.types.auto_enroll_member_accounts.deserialize_cbor(
                data["autoEnrollMemberAccounts"]
            )
        )
    else:
        import typing

        out["auto_enroll_member_accounts"] = typing.cast(
            "capo_compute_optimizer_automation.types.auto_enroll_member_accounts.AutoEnrollMemberAccounts",
            "",
        )
    if data.get("organizationRuleMode") is not None:
        import capo_compute_optimizer_automation.types.organization_rule_mode

        out["organization_rule_mode"] = (
            capo_compute_optimizer_automation.types.organization_rule_mode.deserialize_cbor(
                data["organizationRuleMode"]
            )
        )
    else:
        import typing

        out["organization_rule_mode"] = typing.cast(
            "capo_compute_optimizer_automation.types.organization_rule_mode.OrganizationRuleMode",
            "",
        )
    if data.get("organizationRuleModeSource") is not None:
        import capo_compute_optimizer_automation.types.organization_rule_mode_source

        out["organization_rule_mode_source"] = (
            capo_compute_optimizer_automation.types.organization_rule_mode_source.deserialize_cbor(
                data["organizationRuleModeSource"]
            )
        )
    else:
        raise DeserializationError(
            "OrganizationalUnitInfo.organization_rule_mode_source required"
        )
    return out

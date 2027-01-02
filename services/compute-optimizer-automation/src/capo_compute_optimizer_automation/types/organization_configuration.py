"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.organization_configuration_account_ids
    import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids
    import capo_compute_optimizer_automation.types.rule_apply_order


class OrganizationConfiguration(TypedDict, closed=True):
    rule_apply_order: NotRequired[
        "capo_compute_optimizer_automation.types.rule_apply_order.RuleApplyOrder"
    ]
    """<p>Specifies when organization rules should be applied relative to account rules.</p>"""
    account_ids: NotRequired[
        "capo_compute_optimizer_automation.types.organization_configuration_account_ids.OrganizationConfigurationAccountIds"
    ]
    """<p>The specific Amazon Web Services account IDs where the organization rule should be applied. You can specify up to 50 account IDs.</p>"""
    organizational_unit_ids: NotRequired[
        "capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids.OrganizationConfigurationOrganizationalUnitIds"
    ]
    """<p>The organizational unit (OU) or organization root IDs to include in the organization rule scope. The rule applies to accounts in the specified OUs and their child OUs. You can specify up to 150 IDs.</p>"""
    excluded_organizational_unit_ids: NotRequired[
        "capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids.OrganizationConfigurationOrganizationalUnitIds"
    ]
    """<p>The organizational unit (OU) or organization root IDs to exclude from the organization rule scope. The rule doesn't apply to accounts in the specified OUs or their child OUs. You can specify up to 150 IDs.</p>"""
    excluded_account_ids: NotRequired[
        "capo_compute_optimizer_automation.types.organization_configuration_account_ids.OrganizationConfigurationAccountIds"
    ]
    """<p>The Amazon Web Services account IDs to exclude from the organization rule scope. You can specify up to 50 account IDs. An excluded account remains excluded even if it is in an included OU.</p>"""


# --- awsJson1_0 ser/de ---
def _serialize_aws_json_1_0(value: OrganizationConfiguration) -> dict:
    out: dict = {}
    if "rule_apply_order" in value:
        import capo_compute_optimizer_automation.types.rule_apply_order

        out["ruleApplyOrder"] = (
            capo_compute_optimizer_automation.types.rule_apply_order._serialize_aws_json_1_0(
                value["rule_apply_order"]
            )
        )
    if "account_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["accountIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids._serialize_aws_json_1_0(
                value["account_ids"]
            )
        )
    if "organizational_unit_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["organizationalUnitIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids._serialize_aws_json_1_0(
                value["organizational_unit_ids"]
            )
        )
    if "excluded_organizational_unit_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["excludedOrganizationalUnitIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids._serialize_aws_json_1_0(
                value["excluded_organizational_unit_ids"]
            )
        )
    if "excluded_account_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["excludedAccountIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids._serialize_aws_json_1_0(
                value["excluded_account_ids"]
            )
        )
    return out


def _deserialize_aws_json_1_0(data: dict) -> OrganizationConfiguration:
    out: OrganizationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ruleApplyOrder") is not None:
        import capo_compute_optimizer_automation.types.rule_apply_order

        out["rule_apply_order"] = (
            capo_compute_optimizer_automation.types.rule_apply_order._deserialize_aws_json_1_0(
                data["ruleApplyOrder"]
            )
        )
    if data.get("accountIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["account_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids._deserialize_aws_json_1_0(
                data["accountIds"]
            )
        )
    if data.get("organizationalUnitIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["organizational_unit_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids._deserialize_aws_json_1_0(
                data["organizationalUnitIds"]
            )
        )
    if data.get("excludedOrganizationalUnitIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["excluded_organizational_unit_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids._deserialize_aws_json_1_0(
                data["excludedOrganizationalUnitIds"]
            )
        )
    if data.get("excludedAccountIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["excluded_account_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids._deserialize_aws_json_1_0(
                data["excludedAccountIds"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: OrganizationConfiguration) -> dict:
    out: dict = {}
    if "rule_apply_order" in value:
        import capo_compute_optimizer_automation.types.rule_apply_order

        out["ruleApplyOrder"] = (
            capo_compute_optimizer_automation.types.rule_apply_order._serialize_cbor(
                value["rule_apply_order"]
            )
        )
    if "account_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["accountIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids._serialize_cbor(
                value["account_ids"]
            )
        )
    if "organizational_unit_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["organizationalUnitIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids._serialize_cbor(
                value["organizational_unit_ids"]
            )
        )
    if "excluded_organizational_unit_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["excludedOrganizationalUnitIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids._serialize_cbor(
                value["excluded_organizational_unit_ids"]
            )
        )
    if "excluded_account_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["excludedAccountIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids._serialize_cbor(
                value["excluded_account_ids"]
            )
        )
    return out


def _deserialize_cbor(data: dict) -> OrganizationConfiguration:
    out: OrganizationConfiguration = {}  # type: ignore[typeddict-item]
    if data.get("ruleApplyOrder") is not None:
        import capo_compute_optimizer_automation.types.rule_apply_order

        out["rule_apply_order"] = (
            capo_compute_optimizer_automation.types.rule_apply_order._deserialize_cbor(
                data["ruleApplyOrder"]
            )
        )
    if data.get("accountIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["account_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids._deserialize_cbor(
                data["accountIds"]
            )
        )
    if data.get("organizationalUnitIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["organizational_unit_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids._deserialize_cbor(
                data["organizationalUnitIds"]
            )
        )
    if data.get("excludedOrganizationalUnitIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["excluded_organizational_unit_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids._deserialize_cbor(
                data["excludedOrganizationalUnitIds"]
            )
        )
    if data.get("excludedAccountIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["excluded_account_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids._deserialize_cbor(
                data["excludedAccountIds"]
            )
        )
    return out

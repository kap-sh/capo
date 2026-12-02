"""Generated from Smithy shape ``com.amazonaws.computeoptimizerautomation#OrganizationScope``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_compute_optimizer_automation.types.organization_configuration_account_ids
    import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids


class OrganizationScope(TypedDict, closed=True):
    account_ids: NotRequired[
        "capo_compute_optimizer_automation.types.organization_configuration_account_ids.OrganizationConfigurationAccountIds"
    ]
    """<p>List of Amazon Web Services account IDs to include in the organization scope.</p>"""
    organizational_unit_ids: NotRequired[
        "capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids.OrganizationConfigurationOrganizationalUnitIds"
    ]
    """<p>The organizational unit (OU) or organization root IDs to include in the preview scope. The preview includes accounts in the specified OUs and their child OUs.</p>"""
    excluded_organizational_unit_ids: NotRequired[
        "capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids.OrganizationConfigurationOrganizationalUnitIds"
    ]
    """<p>The organizational unit (OU) or organization root IDs to exclude from the preview scope. The preview doesn't include accounts in the specified OUs or their child OUs.</p>"""
    excluded_account_ids: NotRequired[
        "capo_compute_optimizer_automation.types.organization_configuration_account_ids.OrganizationConfigurationAccountIds"
    ]
    """<p>The Amazon Web Services account IDs to exclude from the preview scope.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: OrganizationScope) -> dict:
    out: dict = {}
    if "account_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["accountIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids.serialize_aws_json_1_0(
                value["account_ids"]
            )
        )
    if "organizational_unit_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["organizationalUnitIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids.serialize_aws_json_1_0(
                value["organizational_unit_ids"]
            )
        )
    if "excluded_organizational_unit_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["excludedOrganizationalUnitIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids.serialize_aws_json_1_0(
                value["excluded_organizational_unit_ids"]
            )
        )
    if "excluded_account_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["excludedAccountIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids.serialize_aws_json_1_0(
                value["excluded_account_ids"]
            )
        )
    return out


def deserialize_aws_json_1_0(data: dict) -> OrganizationScope:
    out: OrganizationScope = {}  # type: ignore[typeddict-item]
    if data.get("accountIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["account_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids.deserialize_aws_json_1_0(
                data["accountIds"]
            )
        )
    if data.get("organizationalUnitIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["organizational_unit_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids.deserialize_aws_json_1_0(
                data["organizationalUnitIds"]
            )
        )
    if data.get("excludedOrganizationalUnitIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["excluded_organizational_unit_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids.deserialize_aws_json_1_0(
                data["excludedOrganizationalUnitIds"]
            )
        )
    if data.get("excludedAccountIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["excluded_account_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids.deserialize_aws_json_1_0(
                data["excludedAccountIds"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: OrganizationScope) -> dict:
    out: dict = {}
    if "account_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["accountIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids.serialize_cbor(
                value["account_ids"]
            )
        )
    if "organizational_unit_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["organizationalUnitIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids.serialize_cbor(
                value["organizational_unit_ids"]
            )
        )
    if "excluded_organizational_unit_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["excludedOrganizationalUnitIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids.serialize_cbor(
                value["excluded_organizational_unit_ids"]
            )
        )
    if "excluded_account_ids" in value:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["excludedAccountIds"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids.serialize_cbor(
                value["excluded_account_ids"]
            )
        )
    return out


def deserialize_cbor(data: dict) -> OrganizationScope:
    out: OrganizationScope = {}  # type: ignore[typeddict-item]
    if data.get("accountIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["account_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids.deserialize_cbor(
                data["accountIds"]
            )
        )
    if data.get("organizationalUnitIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["organizational_unit_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids.deserialize_cbor(
                data["organizationalUnitIds"]
            )
        )
    if data.get("excludedOrganizationalUnitIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids

        out["excluded_organizational_unit_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_organizational_unit_ids.deserialize_cbor(
                data["excludedOrganizationalUnitIds"]
            )
        )
    if data.get("excludedAccountIds") is not None:
        import capo_compute_optimizer_automation.types.organization_configuration_account_ids

        out["excluded_account_ids"] = (
            capo_compute_optimizer_automation.types.organization_configuration_account_ids.deserialize_cbor(
                data["excludedAccountIds"]
            )
        )
    return out

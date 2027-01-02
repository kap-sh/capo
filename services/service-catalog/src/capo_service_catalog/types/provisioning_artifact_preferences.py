"""Generated from Smithy shape ``com.amazonaws.servicecatalog#ProvisioningArtifactPreferences``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_service_catalog.types.stack_set_accounts
    import capo_service_catalog.types.stack_set_regions


class ProvisioningArtifactPreferences(TypedDict, closed=True):
    stack_set_accounts: NotRequired[
        "capo_service_catalog.types.stack_set_accounts.StackSetAccounts"
    ]
    """<p>One or more Amazon Web Services accounts where stack instances are deployed from the stack set. These accounts can be scoped in <code>ProvisioningPreferences$StackSetAccounts</code> and <code>UpdateProvisioningPreferences$StackSetAccounts</code>.</p> <p>Applicable only to a <code>CFN_STACKSET</code> provisioned product type.</p>"""
    stack_set_regions: NotRequired[
        "capo_service_catalog.types.stack_set_regions.StackSetRegions"
    ]
    """<p>One or more Amazon Web Services Regions where stack instances are deployed from the stack set. These Regions can be scoped in <code>ProvisioningPreferences$StackSetRegions</code> and <code>UpdateProvisioningPreferences$StackSetRegions</code>.</p> <p>Applicable only to a <code>CFN_STACKSET</code> provisioned product type.</p>"""


# --- awsJson1_1 ser/de ---
def _deserialize_aws_json_1_1(data: dict) -> ProvisioningArtifactPreferences:
    out: ProvisioningArtifactPreferences = {}  # type: ignore[typeddict-item]
    if data.get("StackSetAccounts") is not None:
        import capo_service_catalog.types.stack_set_accounts

        out["stack_set_accounts"] = (
            capo_service_catalog.types.stack_set_accounts._deserialize_aws_json_1_1(
                data["StackSetAccounts"]
            )
        )
    if data.get("StackSetRegions") is not None:
        import capo_service_catalog.types.stack_set_regions

        out["stack_set_regions"] = (
            capo_service_catalog.types.stack_set_regions._deserialize_aws_json_1_1(
                data["StackSetRegions"]
            )
        )
    return out


# --- rpcv2Cbor ser/de ---
def _deserialize_cbor(data: dict) -> ProvisioningArtifactPreferences:
    out: ProvisioningArtifactPreferences = {}  # type: ignore[typeddict-item]
    if data.get("StackSetAccounts") is not None:
        import capo_service_catalog.types.stack_set_accounts

        out["stack_set_accounts"] = (
            capo_service_catalog.types.stack_set_accounts._deserialize_cbor(
                data["StackSetAccounts"]
            )
        )
    if data.get("StackSetRegions") is not None:
        import capo_service_catalog.types.stack_set_regions

        out["stack_set_regions"] = (
            capo_service_catalog.types.stack_set_regions._deserialize_cbor(
                data["StackSetRegions"]
            )
        )
    return out

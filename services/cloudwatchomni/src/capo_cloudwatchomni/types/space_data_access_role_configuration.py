"""Generated from Smithy shape ``com.amazonaws.cloudwatchomni#SpaceDataAccessRoleConfiguration``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_cloudwatchomni.types.space_data_access_role_managed_policy_list


class SpaceDataAccessRoleConfiguration(TypedDict, closed=True):
    include_policies: NotRequired[
        "capo_cloudwatchomni.types.space_data_access_role_managed_policy_list.SpaceDataAccessRoleManagedPolicyList"
    ]
    """Optional AWS managed policies to attach to the space data access role. Omit or leave empty for none."""


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: SpaceDataAccessRoleConfiguration) -> dict:
    out: dict = {}
    if "include_policies" in value:
        import capo_cloudwatchomni.types.space_data_access_role_managed_policy_list

        out["includePolicies"] = (
            capo_cloudwatchomni.types.space_data_access_role_managed_policy_list._serialize_cbor(
                value["include_policies"]
            )
        )
    return out

"""Generated from Smithy shape ``com.amazonaws.iam#OrderedOrganizationPolicyType``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_iam.types.simulation_policy_list_type


class OrderedOrganizationPolicyType(TypedDict, closed=True):
    service_control_policy_input_list: NotRequired[
        "capo_iam.types.simulation_policy_list_type.SimulationPolicyListType"
    ]
    """<p>A list of SCP documents that apply at this level of the Organizations hierarchy. Each document is specified as a string containing the complete, valid JSON text of an SCP.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: OrderedOrganizationPolicyType, pairs: list[tuple[str, str]], prefix: str
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    if "service_control_policy_input_list" in value:
        import capo_iam.types.simulation_policy_list_type

        capo_iam.types.simulation_policy_list_type._serialize_query(
            value["service_control_policy_input_list"],
            pairs,
            f"{key_prefix}ServiceControlPolicyInputList",
        )

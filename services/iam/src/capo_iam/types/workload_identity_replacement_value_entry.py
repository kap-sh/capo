"""Generated from Smithy shape ``com.amazonaws.iam#WorkloadIdentityReplacementValueEntry``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_iam.types.workload_identity_replacement_value_list_type


class WorkloadIdentityReplacementValueEntry(TypedDict, closed=True):
    values: "capo_iam.types.workload_identity_replacement_value_list_type.workloadIdentityReplacementValueListType"
    """<p>The values this entry supplies to the template definition.</p> <p>The value is a list rather than a single string because a policy condition routinely takes several values.</p>"""


# --- awsQuery ser/de ---
def _serialize_query(
    value: WorkloadIdentityReplacementValueEntry,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    key_prefix = f"{prefix}." if prefix else ""
    import capo_iam.types.workload_identity_replacement_value_list_type

    capo_iam.types.workload_identity_replacement_value_list_type._serialize_query(
        value["values"], pairs, f"{key_prefix}Values"
    )

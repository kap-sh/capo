"""Generated from Smithy shape ``com.amazonaws.iam#mapStringWorkloadIdentityReplacementValueEntry``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_iam.types.string_type
    import capo_iam.types.workload_identity_replacement_value_entry

mapStringWorkloadIdentityReplacementValueEntry: TypeAlias = dict[
    "capo_iam.types.string_type.stringType",
    "capo_iam.types.workload_identity_replacement_value_entry.WorkloadIdentityReplacementValueEntry",
]


# --- awsQuery ser/de ---
def _serialize_query(
    input_to_serialize: mapStringWorkloadIdentityReplacementValueEntry,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    import capo_iam.types.workload_identity_replacement_value_entry

    for n, (key, value) in enumerate(input_to_serialize.items(), 1):
        pairs.append((f"{prefix}.entry.{n}.key", str(key)))
        capo_iam.types.workload_identity_replacement_value_entry._serialize_query(
            value, pairs, f"{prefix}.entry.{n}.value"
        )


def _serialize_query_flat(
    input_to_serialize: mapStringWorkloadIdentityReplacementValueEntry,
    pairs: list[tuple[str, str]],
    prefix: str,
) -> None:
    import capo_iam.types.workload_identity_replacement_value_entry

    for n, (key, value) in enumerate(input_to_serialize.items(), 1):
        pairs.append((f"{prefix}.{n}.key", str(key)))
        capo_iam.types.workload_identity_replacement_value_entry._serialize_query(
            value, pairs, f"{prefix}.{n}.value"
        )

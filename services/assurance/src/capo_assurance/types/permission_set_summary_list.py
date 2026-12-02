"""Generated from Smithy shape ``com.amazonaws.assurance#PermissionSetSummaryList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_assurance.types.permission_set_summary

PermissionSetSummaryList: TypeAlias = list[
    "capo_assurance.types.permission_set_summary.PermissionSetSummary"
]


# --- rpcv2Cbor ser/de ---
def serialize_cbor(value: PermissionSetSummaryList) -> list:
    import capo_assurance.types.permission_set_summary

    out: list = []
    for item in value:
        out.append(capo_assurance.types.permission_set_summary.serialize_cbor(item))
    return out


def deserialize_cbor(data: list) -> PermissionSetSummaryList:
    import capo_assurance.types.permission_set_summary

    out: PermissionSetSummaryList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_assurance.types.permission_set_summary.deserialize_cbor(item))
    return out

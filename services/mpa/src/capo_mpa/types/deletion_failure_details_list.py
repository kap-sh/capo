"""Generated from Smithy shape ``com.amazonaws.mpa#DeletionFailureDetailsList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_mpa.types.deletion_failure_detail

DeletionFailureDetailsList: TypeAlias = list[
    "capo_mpa.types.deletion_failure_detail.DeletionFailureDetail"
]


# --- restJson1 ser/de ---
def serialize_json(value: DeletionFailureDetailsList) -> list:
    import capo_mpa.types.deletion_failure_detail

    out: list = []
    for item in value:
        out.append(capo_mpa.types.deletion_failure_detail.serialize_json(item))
    return out


def deserialize_json(data: list) -> DeletionFailureDetailsList:
    import capo_mpa.types.deletion_failure_detail

    out: DeletionFailureDetailsList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_mpa.types.deletion_failure_detail.deserialize_json(item))
    return out

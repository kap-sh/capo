"""Generated from Smithy shape ``com.amazonaws.rtbfabric#ErrorDetails``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_rtbfabric.types.error_detail

ErrorDetails: TypeAlias = list["capo_rtbfabric.types.error_detail.ErrorDetail"]


# --- restJson1 ser/de ---
def serialize_json(value: ErrorDetails) -> list:
    import capo_rtbfabric.types.error_detail

    out: list = []
    for item in value:
        out.append(capo_rtbfabric.types.error_detail.serialize_json(item))
    return out


def deserialize_json(data: list) -> ErrorDetails:
    import capo_rtbfabric.types.error_detail

    out: ErrorDetails = []
    for item in data:
        if item is None:
            continue
        out.append(capo_rtbfabric.types.error_detail.deserialize_json(item))
    return out

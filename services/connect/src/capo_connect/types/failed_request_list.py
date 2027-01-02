"""Generated from Smithy shape ``com.amazonaws.connect#FailedRequestList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_connect.types.failed_request

FailedRequestList: TypeAlias = list["capo_connect.types.failed_request.FailedRequest"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> FailedRequestList:
    import capo_connect.types.failed_request

    out: FailedRequestList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_connect.types.failed_request._deserialize_json(item))
    return out

"""Generated from Smithy shape ``com.amazonaws.securitylake#LogSourceList``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_securitylake.types.log_source

LogSourceList: TypeAlias = list["capo_securitylake.types.log_source.LogSource"]


# --- restJson1 ser/de ---
def _deserialize_json(data: list) -> LogSourceList:
    import capo_securitylake.types.log_source

    out: LogSourceList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_securitylake.types.log_source._deserialize_json(item))
    return out

"""Generated from Smithy shape ``com.amazonaws.devopsagent#WebIdentityTokenAudienceList``."""

from typing import TypeAlias

WebIdentityTokenAudienceList: TypeAlias = list["str"]


# --- restJson1 ser/de ---
def _serialize_json(value: WebIdentityTokenAudienceList) -> list:
    return list(value)


def _deserialize_json(data: list) -> WebIdentityTokenAudienceList:
    return [item for item in data if item is not None]

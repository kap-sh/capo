"""Generated from Smithy shape ``com.amazonaws.ssmincidents#EngagementSet``."""

from typing import TYPE_CHECKING, TypeAlias

if TYPE_CHECKING:
    import capo_ssm_incidents.types.ssm_contacts_arn

EngagementSet: TypeAlias = list[
    "capo_ssm_incidents.types.ssm_contacts_arn.SsmContactsArn"
]


# --- restJson1 ser/de ---
def _serialize_json(value: EngagementSet) -> list:
    return list(value)


def _deserialize_json(data: list) -> EngagementSet:
    return [item for item in data if item is not None]

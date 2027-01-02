"""Generated from Smithy shape ``com.amazonaws.bedrockagentcorecontrol#RecordExpirySpecification``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_agentcore_control.errors import (
    SerializationError,
)
from capo_bedrock_agentcore_control.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_agentcore_control.types.record_expiry_action
    import capo_bedrock_agentcore_control.types.record_expiry_duration_days


class RecordExpirySpecificationRecordExpiryDurationDaysMember(TypedDict, closed=True):
    recordExpiryDurationDays: "capo_bedrock_agentcore_control.types.record_expiry_duration_days.RecordExpiryDurationDays"


class RecordExpirySpecificationActionMember(TypedDict, closed=True):
    action: (
        "capo_bedrock_agentcore_control.types.record_expiry_action.RecordExpiryAction"
    )


RecordExpirySpecification: TypeAlias = (
    RecordExpirySpecificationRecordExpiryDurationDaysMember
    | RecordExpirySpecificationActionMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RecordExpirySpecification) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RecordExpirySpecification: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "recordExpiryDurationDays" in value:
        return {"recordExpiryDurationDays": value["recordExpiryDurationDays"]}
    elif "action" in value:
        import capo_bedrock_agentcore_control.types.record_expiry_action

        return {
            "action": capo_bedrock_agentcore_control.types.record_expiry_action._serialize_json(
                value["action"]
            )
        }
    else:
        raise SerializationError("RecordExpirySpecification: no variant present")

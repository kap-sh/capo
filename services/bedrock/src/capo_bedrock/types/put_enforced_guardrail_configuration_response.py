"""Generated from Smithy shape ``com.amazonaws.bedrock#PutEnforcedGuardrailConfigurationResponse``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_bedrock.types.account_enforced_guardrail_configuration_id
    import capo_bedrock.types.timestamp


class PutEnforcedGuardrailConfigurationResponse(TypedDict, closed=True):
    config_id: NotRequired[
        "capo_bedrock.types.account_enforced_guardrail_configuration_id.AccountEnforcedGuardrailConfigurationId"
    ]
    """<p>Unique ID for the account enforced configuration.</p>"""
    updated_at: NotRequired["capo_bedrock.types.timestamp.Timestamp"]
    """<p>Timestamp.</p>"""
    updated_by: NotRequired["str"]
    """<p>The ARN of the role used to update the configuration.</p>"""


# --- restJson1 ser/de ---
def _deserialize_json(data: dict) -> PutEnforcedGuardrailConfigurationResponse:
    out: PutEnforcedGuardrailConfigurationResponse = {}  # type: ignore[typeddict-item]
    if data.get("configId") is not None:
        out["config_id"] = data["configId"]
    if data.get("updatedAt") is not None:
        import capo_bedrock.types.timestamp

        out["updated_at"] = capo_bedrock.types.timestamp._deserialize_json(
            data["updatedAt"]
        )
    if data.get("updatedBy") is not None:
        out["updated_by"] = data["updatedBy"]
    return out

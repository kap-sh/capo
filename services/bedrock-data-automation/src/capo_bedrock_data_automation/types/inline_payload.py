"""Generated from Smithy shape ``com.amazonaws.bedrockdataautomation#InlinePayload``."""

from typing import TYPE_CHECKING, Any, TypeAlias

from typing_extensions import TypedDict

from capo_bedrock_data_automation.errors import SerializationError
from capo_bedrock_data_automation.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_bedrock_data_automation.types.delete_entities_info
    import capo_bedrock_data_automation.types.upsert_entities_info


class InlinePayloadUpsertEntitiesInfoMember(TypedDict, closed=True):
    upsertEntitiesInfo: (
        "capo_bedrock_data_automation.types.upsert_entities_info.UpsertEntitiesInfo"
    )


class InlinePayloadDeleteEntitiesInfoMember(TypedDict, closed=True):
    deleteEntitiesInfo: (
        "capo_bedrock_data_automation.types.delete_entities_info.DeleteEntitiesInfo"
    )


InlinePayload: TypeAlias = (
    InlinePayloadUpsertEntitiesInfoMember
    | InlinePayloadDeleteEntitiesInfoMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: InlinePayload) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"InlinePayload: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "upsertEntitiesInfo" in value:
        import capo_bedrock_data_automation.types.upsert_entities_info

        return {
            "upsertEntitiesInfo": capo_bedrock_data_automation.types.upsert_entities_info._serialize_json(
                value["upsertEntitiesInfo"]
            )
        }
    elif "deleteEntitiesInfo" in value:
        import capo_bedrock_data_automation.types.delete_entities_info

        return {
            "deleteEntitiesInfo": capo_bedrock_data_automation.types.delete_entities_info._serialize_json(
                value["deleteEntitiesInfo"]
            )
        }
    else:
        raise SerializationError("InlinePayload: no variant present")


def _redact_sensitive(value: InlinePayload) -> dict[str, Any]:
    out: dict[str, Any] = dict(value)
    if "upsertEntitiesInfo" in value:
        import capo_bedrock_data_automation.types.upsert_entities_info

        out["upsertEntitiesInfo"] = (
            capo_bedrock_data_automation.types.upsert_entities_info._redact_sensitive(
                value["upsertEntitiesInfo"]
            )
        )
    return out

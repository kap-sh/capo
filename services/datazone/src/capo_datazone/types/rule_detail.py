"""Generated from Smithy shape ``com.amazonaws.datazone#RuleDetail``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_datazone.errors import DeserializationError, SerializationError
from capo_datazone.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_datazone.types.glossary_term_enforcement_detail
    import capo_datazone.types.metadata_form_enforcement_detail


class RuleDetailMetadataFormEnforcementDetailMember(TypedDict, closed=True):
    metadataFormEnforcementDetail: "capo_datazone.types.metadata_form_enforcement_detail.MetadataFormEnforcementDetail"


class RuleDetailGlossaryTermEnforcementDetailMember(TypedDict, closed=True):
    glossaryTermEnforcementDetail: "capo_datazone.types.glossary_term_enforcement_detail.GlossaryTermEnforcementDetail"


RuleDetail: TypeAlias = (
    RuleDetailMetadataFormEnforcementDetailMember
    | RuleDetailGlossaryTermEnforcementDetailMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: RuleDetail) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"RuleDetail: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "metadataFormEnforcementDetail" in value:
        import capo_datazone.types.metadata_form_enforcement_detail

        return {
            "metadataFormEnforcementDetail": capo_datazone.types.metadata_form_enforcement_detail._serialize_json(
                value["metadataFormEnforcementDetail"]
            )
        }
    elif "glossaryTermEnforcementDetail" in value:
        import capo_datazone.types.glossary_term_enforcement_detail

        return {
            "glossaryTermEnforcementDetail": capo_datazone.types.glossary_term_enforcement_detail._serialize_json(
                value["glossaryTermEnforcementDetail"]
            )
        }
    else:
        raise SerializationError("RuleDetail: no variant present")


def _deserialize_json(data: dict) -> RuleDetail:
    if data.get("metadataFormEnforcementDetail") is not None:
        import capo_datazone.types.metadata_form_enforcement_detail

        return {
            "metadataFormEnforcementDetail": capo_datazone.types.metadata_form_enforcement_detail._deserialize_json(
                data["metadataFormEnforcementDetail"]
            )
        }
    elif data.get("glossaryTermEnforcementDetail") is not None:
        import capo_datazone.types.glossary_term_enforcement_detail

        return {
            "glossaryTermEnforcementDetail": capo_datazone.types.glossary_term_enforcement_detail._deserialize_json(
                data["glossaryTermEnforcementDetail"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("RuleDetail: no recognized variant key")

"""Generated from Smithy shape ``com.amazonaws.connecthealth#BaseSectionSelection``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_connecthealth.errors import SerializationError
from capo_connecthealth.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_connecthealth.types.all_base_sections
    import capo_connecthealth.types.section_name_list


class BaseSectionSelectionAllSectionsMember(TypedDict, closed=True):
    allSections: "capo_connecthealth.types.all_base_sections.AllBaseSections"


class BaseSectionSelectionSectionNamesMember(TypedDict, closed=True):
    sectionNames: "capo_connecthealth.types.section_name_list.SectionNameList"


BaseSectionSelection: TypeAlias = (
    BaseSectionSelectionAllSectionsMember
    | BaseSectionSelectionSectionNamesMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def _serialize_json(value: BaseSectionSelection) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"BaseSectionSelection: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "allSections" in value:
        import capo_connecthealth.types.all_base_sections

        return {
            "allSections": capo_connecthealth.types.all_base_sections._serialize_json(
                value["allSections"]
            )
        }
    elif "sectionNames" in value:
        import capo_connecthealth.types.section_name_list

        return {
            "sectionNames": capo_connecthealth.types.section_name_list._serialize_json(
                value["sectionNames"]
            )
        }
    else:
        raise SerializationError("BaseSectionSelection: no variant present")

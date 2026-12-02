"""Generated from Smithy shape ``com.amazonaws.marketplacecatalog#ContentAlternatives``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_catalog.errors import DeserializationError, SerializationError
from capo_marketplace_catalog.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_catalog.types.additional_resources_alternative_list
    import capo_marketplace_catalog.types.case_studies_alternative_list
    import capo_marketplace_catalog.types.text_alternative_list
    import capo_marketplace_catalog.types.text_list_alternative_list
    import capo_marketplace_catalog.types.use_cases_alternative_list


class ContentAlternativesTextMember(TypedDict, closed=True):
    Text: "capo_marketplace_catalog.types.text_alternative_list.TextAlternativeList"


class ContentAlternativesTextListMember(TypedDict, closed=True):
    TextList: "capo_marketplace_catalog.types.text_list_alternative_list.TextListAlternativeList"


class ContentAlternativesAdditionalResourcesMember(TypedDict, closed=True):
    AdditionalResources: "capo_marketplace_catalog.types.additional_resources_alternative_list.AdditionalResourcesAlternativeList"


class ContentAlternativesUseCasesMember(TypedDict, closed=True):
    UseCases: "capo_marketplace_catalog.types.use_cases_alternative_list.UseCasesAlternativeList"


class ContentAlternativesCaseStudiesMember(TypedDict, closed=True):
    CaseStudies: "capo_marketplace_catalog.types.case_studies_alternative_list.CaseStudiesAlternativeList"


ContentAlternatives: TypeAlias = (
    ContentAlternativesTextMember
    | ContentAlternativesTextListMember
    | ContentAlternativesAdditionalResourcesMember
    | ContentAlternativesUseCasesMember
    | ContentAlternativesCaseStudiesMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: ContentAlternatives) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ContentAlternatives: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "Text" in value:
        import capo_marketplace_catalog.types.text_alternative_list

        return {
            "Text": capo_marketplace_catalog.types.text_alternative_list.serialize_json(
                value["Text"]
            )
        }
    elif "TextList" in value:
        import capo_marketplace_catalog.types.text_list_alternative_list

        return {
            "TextList": capo_marketplace_catalog.types.text_list_alternative_list.serialize_json(
                value["TextList"]
            )
        }
    elif "AdditionalResources" in value:
        import capo_marketplace_catalog.types.additional_resources_alternative_list

        return {
            "AdditionalResources": capo_marketplace_catalog.types.additional_resources_alternative_list.serialize_json(
                value["AdditionalResources"]
            )
        }
    elif "UseCases" in value:
        import capo_marketplace_catalog.types.use_cases_alternative_list

        return {
            "UseCases": capo_marketplace_catalog.types.use_cases_alternative_list.serialize_json(
                value["UseCases"]
            )
        }
    elif "CaseStudies" in value:
        import capo_marketplace_catalog.types.case_studies_alternative_list

        return {
            "CaseStudies": capo_marketplace_catalog.types.case_studies_alternative_list.serialize_json(
                value["CaseStudies"]
            )
        }
    else:
        raise SerializationError("ContentAlternatives: no variant present")


def deserialize_json(data: dict) -> ContentAlternatives:
    if data.get("Text") is not None:
        import capo_marketplace_catalog.types.text_alternative_list

        return {
            "Text": capo_marketplace_catalog.types.text_alternative_list.deserialize_json(
                data["Text"]
            )
        }
    elif data.get("TextList") is not None:
        import capo_marketplace_catalog.types.text_list_alternative_list

        return {
            "TextList": capo_marketplace_catalog.types.text_list_alternative_list.deserialize_json(
                data["TextList"]
            )
        }
    elif data.get("AdditionalResources") is not None:
        import capo_marketplace_catalog.types.additional_resources_alternative_list

        return {
            "AdditionalResources": capo_marketplace_catalog.types.additional_resources_alternative_list.deserialize_json(
                data["AdditionalResources"]
            )
        }
    elif data.get("UseCases") is not None:
        import capo_marketplace_catalog.types.use_cases_alternative_list

        return {
            "UseCases": capo_marketplace_catalog.types.use_cases_alternative_list.deserialize_json(
                data["UseCases"]
            )
        }
    elif data.get("CaseStudies") is not None:
        import capo_marketplace_catalog.types.case_studies_alternative_list

        return {
            "CaseStudies": capo_marketplace_catalog.types.case_studies_alternative_list.deserialize_json(
                data["CaseStudies"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ContentAlternatives: no recognized variant key")

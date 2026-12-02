"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListingAttributeResults``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_discovery.errors import DeserializationError, SerializationError
from capo_marketplace_discovery.types._unknown import UnknownUnionMember

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.case_study
    import capo_marketplace_discovery.types.specialization_detail
    import capo_marketplace_discovery.types.trust_center_certification_attribute
    import capo_marketplace_discovery.types.trust_center_control
    import capo_marketplace_discovery.types.trust_center_document_attribute
    import capo_marketplace_discovery.types.trust_center_faq_attribute
    import capo_marketplace_discovery.types.trust_center_source
    import capo_marketplace_discovery.types.trust_center_update_attribute


class ListingAttributeResultsCaseStudyMember(TypedDict, closed=True):
    caseStudy: "capo_marketplace_discovery.types.case_study.CaseStudy"


class ListingAttributeResultsSpecializationDetailMember(TypedDict, closed=True):
    specializationDetail: (
        "capo_marketplace_discovery.types.specialization_detail.SpecializationDetail"
    )


class ListingAttributeResultsTrustCenterSourceMember(TypedDict, closed=True):
    trustCenterSource: (
        "capo_marketplace_discovery.types.trust_center_source.TrustCenterSource"
    )


class ListingAttributeResultsTrustCenterCertificationMember(TypedDict, closed=True):
    trustCenterCertification: "capo_marketplace_discovery.types.trust_center_certification_attribute.TrustCenterCertificationAttribute"


class ListingAttributeResultsTrustCenterDocumentMember(TypedDict, closed=True):
    trustCenterDocument: "capo_marketplace_discovery.types.trust_center_document_attribute.TrustCenterDocumentAttribute"


class ListingAttributeResultsTrustCenterControlMember(TypedDict, closed=True):
    trustCenterControl: (
        "capo_marketplace_discovery.types.trust_center_control.TrustCenterControl"
    )


class ListingAttributeResultsTrustCenterFaqMember(TypedDict, closed=True):
    trustCenterFaq: "capo_marketplace_discovery.types.trust_center_faq_attribute.TrustCenterFaqAttribute"


class ListingAttributeResultsTrustCenterUpdateMember(TypedDict, closed=True):
    trustCenterUpdate: "capo_marketplace_discovery.types.trust_center_update_attribute.TrustCenterUpdateAttribute"


ListingAttributeResults: TypeAlias = (
    ListingAttributeResultsCaseStudyMember
    | ListingAttributeResultsSpecializationDetailMember
    | ListingAttributeResultsTrustCenterSourceMember
    | ListingAttributeResultsTrustCenterCertificationMember
    | ListingAttributeResultsTrustCenterDocumentMember
    | ListingAttributeResultsTrustCenterControlMember
    | ListingAttributeResultsTrustCenterFaqMember
    | ListingAttributeResultsTrustCenterUpdateMember
    | UnknownUnionMember
)


# --- restJson1 ser/de ---
def serialize_json(value: ListingAttributeResults) -> dict:
    if "$unknown" in value:
        raise SerializationError(
            f"ListingAttributeResults: cannot serialize unknown variant {value['$unknown']['name']!r}"
        )
    elif "caseStudy" in value:
        import capo_marketplace_discovery.types.case_study

        return {
            "caseStudy": capo_marketplace_discovery.types.case_study.serialize_json(
                value["caseStudy"]
            )
        }
    elif "specializationDetail" in value:
        import capo_marketplace_discovery.types.specialization_detail

        return {
            "specializationDetail": capo_marketplace_discovery.types.specialization_detail.serialize_json(
                value["specializationDetail"]
            )
        }
    elif "trustCenterSource" in value:
        import capo_marketplace_discovery.types.trust_center_source

        return {
            "trustCenterSource": capo_marketplace_discovery.types.trust_center_source.serialize_json(
                value["trustCenterSource"]
            )
        }
    elif "trustCenterCertification" in value:
        import capo_marketplace_discovery.types.trust_center_certification_attribute

        return {
            "trustCenterCertification": capo_marketplace_discovery.types.trust_center_certification_attribute.serialize_json(
                value["trustCenterCertification"]
            )
        }
    elif "trustCenterDocument" in value:
        import capo_marketplace_discovery.types.trust_center_document_attribute

        return {
            "trustCenterDocument": capo_marketplace_discovery.types.trust_center_document_attribute.serialize_json(
                value["trustCenterDocument"]
            )
        }
    elif "trustCenterControl" in value:
        import capo_marketplace_discovery.types.trust_center_control

        return {
            "trustCenterControl": capo_marketplace_discovery.types.trust_center_control.serialize_json(
                value["trustCenterControl"]
            )
        }
    elif "trustCenterFaq" in value:
        import capo_marketplace_discovery.types.trust_center_faq_attribute

        return {
            "trustCenterFaq": capo_marketplace_discovery.types.trust_center_faq_attribute.serialize_json(
                value["trustCenterFaq"]
            )
        }
    elif "trustCenterUpdate" in value:
        import capo_marketplace_discovery.types.trust_center_update_attribute

        return {
            "trustCenterUpdate": capo_marketplace_discovery.types.trust_center_update_attribute.serialize_json(
                value["trustCenterUpdate"]
            )
        }
    else:
        raise SerializationError("ListingAttributeResults: no variant present")


def deserialize_json(data: dict) -> ListingAttributeResults:
    if data.get("caseStudy") is not None:
        import capo_marketplace_discovery.types.case_study

        return {
            "caseStudy": capo_marketplace_discovery.types.case_study.deserialize_json(
                data["caseStudy"]
            )
        }
    elif data.get("specializationDetail") is not None:
        import capo_marketplace_discovery.types.specialization_detail

        return {
            "specializationDetail": capo_marketplace_discovery.types.specialization_detail.deserialize_json(
                data["specializationDetail"]
            )
        }
    elif data.get("trustCenterSource") is not None:
        import capo_marketplace_discovery.types.trust_center_source

        return {
            "trustCenterSource": capo_marketplace_discovery.types.trust_center_source.deserialize_json(
                data["trustCenterSource"]
            )
        }
    elif data.get("trustCenterCertification") is not None:
        import capo_marketplace_discovery.types.trust_center_certification_attribute

        return {
            "trustCenterCertification": capo_marketplace_discovery.types.trust_center_certification_attribute.deserialize_json(
                data["trustCenterCertification"]
            )
        }
    elif data.get("trustCenterDocument") is not None:
        import capo_marketplace_discovery.types.trust_center_document_attribute

        return {
            "trustCenterDocument": capo_marketplace_discovery.types.trust_center_document_attribute.deserialize_json(
                data["trustCenterDocument"]
            )
        }
    elif data.get("trustCenterControl") is not None:
        import capo_marketplace_discovery.types.trust_center_control

        return {
            "trustCenterControl": capo_marketplace_discovery.types.trust_center_control.deserialize_json(
                data["trustCenterControl"]
            )
        }
    elif data.get("trustCenterFaq") is not None:
        import capo_marketplace_discovery.types.trust_center_faq_attribute

        return {
            "trustCenterFaq": capo_marketplace_discovery.types.trust_center_faq_attribute.deserialize_json(
                data["trustCenterFaq"]
            )
        }
    elif data.get("trustCenterUpdate") is not None:
        import capo_marketplace_discovery.types.trust_center_update_attribute

        return {
            "trustCenterUpdate": capo_marketplace_discovery.types.trust_center_update_attribute.deserialize_json(
                data["trustCenterUpdate"]
            )
        }
    else:
        name = next(
            (k for k, v in data.items() if v is not None and k != "__type"), None
        )
        if name is not None:
            return {"$unknown": {"name": name}}
        raise DeserializationError("ListingAttributeResults: no recognized variant key")

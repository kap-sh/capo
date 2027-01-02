"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#ListingAttributeResults``."""

from typing import TYPE_CHECKING, TypeAlias

from typing_extensions import TypedDict

from capo_marketplace_discovery.errors import DeserializationError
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
def _deserialize_json(data: dict) -> ListingAttributeResults:
    if data.get("caseStudy") is not None:
        import capo_marketplace_discovery.types.case_study

        return {
            "caseStudy": capo_marketplace_discovery.types.case_study._deserialize_json(
                data["caseStudy"]
            )
        }
    elif data.get("specializationDetail") is not None:
        import capo_marketplace_discovery.types.specialization_detail

        return {
            "specializationDetail": capo_marketplace_discovery.types.specialization_detail._deserialize_json(
                data["specializationDetail"]
            )
        }
    elif data.get("trustCenterSource") is not None:
        import capo_marketplace_discovery.types.trust_center_source

        return {
            "trustCenterSource": capo_marketplace_discovery.types.trust_center_source._deserialize_json(
                data["trustCenterSource"]
            )
        }
    elif data.get("trustCenterCertification") is not None:
        import capo_marketplace_discovery.types.trust_center_certification_attribute

        return {
            "trustCenterCertification": capo_marketplace_discovery.types.trust_center_certification_attribute._deserialize_json(
                data["trustCenterCertification"]
            )
        }
    elif data.get("trustCenterDocument") is not None:
        import capo_marketplace_discovery.types.trust_center_document_attribute

        return {
            "trustCenterDocument": capo_marketplace_discovery.types.trust_center_document_attribute._deserialize_json(
                data["trustCenterDocument"]
            )
        }
    elif data.get("trustCenterControl") is not None:
        import capo_marketplace_discovery.types.trust_center_control

        return {
            "trustCenterControl": capo_marketplace_discovery.types.trust_center_control._deserialize_json(
                data["trustCenterControl"]
            )
        }
    elif data.get("trustCenterFaq") is not None:
        import capo_marketplace_discovery.types.trust_center_faq_attribute

        return {
            "trustCenterFaq": capo_marketplace_discovery.types.trust_center_faq_attribute._deserialize_json(
                data["trustCenterFaq"]
            )
        }
    elif data.get("trustCenterUpdate") is not None:
        import capo_marketplace_discovery.types.trust_center_update_attribute

        return {
            "trustCenterUpdate": capo_marketplace_discovery.types.trust_center_update_attribute._deserialize_json(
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

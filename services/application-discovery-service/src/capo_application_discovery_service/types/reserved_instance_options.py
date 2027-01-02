"""Generated from Smithy shape ``com.amazonaws.applicationdiscoveryservice#ReservedInstanceOptions``."""

from typing import TYPE_CHECKING

from typing_extensions import TypedDict

if TYPE_CHECKING:
    import capo_application_discovery_service.types.offering_class
    import capo_application_discovery_service.types.purchasing_option
    import capo_application_discovery_service.types.term_length


class ReservedInstanceOptions(TypedDict, closed=True):
    purchasing_option: (
        "capo_application_discovery_service.types.purchasing_option.PurchasingOption"
    )
    """<p> The payment plan to use for your Reserved Instance. </p>"""
    offering_class: (
        "capo_application_discovery_service.types.offering_class.OfferingClass"
    )
    """<p> The flexibility to change the instance types needed for your Reserved Instance. </p>"""
    term_length: "capo_application_discovery_service.types.term_length.TermLength"
    """<p> The preferred duration of the Reserved Instance term. </p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ReservedInstanceOptions) -> dict:
    out: dict = {}
    import capo_application_discovery_service.types.purchasing_option

    out["purchasingOption"] = (
        capo_application_discovery_service.types.purchasing_option._serialize_aws_json_1_1(
            value["purchasing_option"]
        )
    )
    import capo_application_discovery_service.types.offering_class

    out["offeringClass"] = (
        capo_application_discovery_service.types.offering_class._serialize_aws_json_1_1(
            value["offering_class"]
        )
    )
    import capo_application_discovery_service.types.term_length

    out["termLength"] = (
        capo_application_discovery_service.types.term_length._serialize_aws_json_1_1(
            value["term_length"]
        )
    )
    return out

"""Generated from Smithy shape ``com.amazonaws.health#DescribeEventDetailsForOrganizationRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_health.types.locale
    import capo_health.types.organization_event_detail_filters_list


class DescribeEventDetailsForOrganizationRequest(TypedDict, closed=True):
    organization_event_detail_filters: "capo_health.types.organization_event_detail_filters_list.OrganizationEventDetailFiltersList"
    """<p>A set of JSON elements that includes the <code>awsAccountId</code> and the <code>eventArn</code>.</p>"""
    locale: NotRequired["capo_health.types.locale.locale"]
    """<p>The locale (language) to return information in. English (en) is the default and the only supported value at this time.</p>"""


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: DescribeEventDetailsForOrganizationRequest) -> dict:
    out: dict = {}
    import capo_health.types.organization_event_detail_filters_list

    out["organizationEventDetailFilters"] = (
        capo_health.types.organization_event_detail_filters_list._serialize_aws_json_1_1(
            value["organization_event_detail_filters"]
        )
    )
    if "locale" in value:
        out["locale"] = value["locale"]
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: DescribeEventDetailsForOrganizationRequest) -> dict:
    out: dict = {}
    import capo_health.types.organization_event_detail_filters_list

    out["organizationEventDetailFilters"] = (
        capo_health.types.organization_event_detail_filters_list._serialize_cbor(
            value["organization_event_detail_filters"]
        )
    )
    if "locale" in value:
        out["locale"] = value["locale"]
    return out

"""Generated from Smithy shape ``com.amazonaws.marketplacediscovery#SearchFacetsInput``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_marketplace_discovery.types.facet_type_list
    import capo_marketplace_discovery.types.locale
    import capo_marketplace_discovery.types.next_token
    import capo_marketplace_discovery.types.search_filter_list
    import capo_marketplace_discovery.types.search_text


class SearchFacetsInput(TypedDict, closed=True):
    locale: NotRequired["capo_marketplace_discovery.types.locale.Locale"]
    """<p>The preferred locale for response content, as a Best Current Practice 47 (BCP 47) language tag or a comma-separated priority list of language tags. See <code>Locale</code> for supported values, constraints, fallback behavior, and the default locale. If you omit this field, the service returns content in the default locale.</p>"""
    search_text: NotRequired["capo_marketplace_discovery.types.search_text.SearchText"]
    """<p>The search query text to filter listings before retrieving facets.</p>"""
    filters: NotRequired[
        "capo_marketplace_discovery.types.search_filter_list.SearchFilterList"
    ]
    """<p>Filters to apply before retrieving facets. A result must match every filter. Within one filter, a result matches if it has any of the values.</p>"""
    facet_types: NotRequired[
        "capo_marketplace_discovery.types.facet_type_list.FacetTypeList"
    ]
    """<p>The facet types to retrieve. If you omit this field or leave it empty, the service returns all available facets. The values for each facet type are as follows:</p> <dl> <dt>AVERAGE_CUSTOMER_RATING</dt> <dd> <p>Average customer ratings. To filter by rating, use <code>MIN_AVERAGE_CUSTOMER_RATING</code> and <code>MAX_AVERAGE_CUSTOMER_RATING</code>.</p> </dd> <dt>CATEGORY</dt> <dd> <p>Category identifiers.</p> </dd> <dt>CERTIFICATES</dt> <dd> <p>Certification identifiers, such as <code>ISO_27001</code> or <code>SOC2_TYPE_2</code>.</p> </dd> <dt>DEPLOYED_ON_AWS</dt> <dd> <p>The single value <code>DEPLOYED_ON_AWS</code>, for listings whose products are deployed on AWS infrastructure.</p> </dd> <dt>FULFILLMENT_OPTION_TYPE</dt> <dd> <p>Fulfillment option types, such as <code>SAAS</code>, <code>AMAZON_MACHINE_IMAGE</code>, or <code>CONTAINER</code>.</p> </dd> <dt>NUMBER_OF_PRODUCTS</dt> <dd> <p> <code>SINGLE_PRODUCT</code> for single-product listings and <code>MULTI_PRODUCT</code> for multi-product solutions.</p> </dd> <dt>PAYMENT_PROTOCOL</dt> <dd> <p> <code>PaymentProtocolType</code> values, such as <code>X402</code>.</p> </dd> <dt>PRICING_MODEL</dt> <dd> <p>Pricing models, such as <code>BYOL</code> or <code>USAGE</code>.</p> </dd> <dt>PRICING_UNIT</dt> <dd> <p>Pricing units, such as <code>USERS</code>, <code>HOSTS</code>, or <code>REQUESTS</code>.</p> </dd> <dt>PUBLISHER</dt> <dd> <p>Publisher identifiers.</p> </dd> <dt>SELLER_ENGAGEMENT</dt> <dd> <p> <code>SellerEngagementType</code> values, such as <code>BUY_NOW</code> or <code>REQUEST_FOR_DEMO</code>.</p> </dd> <dt>SPECIALIZATION</dt> <dd> <p>Specialization identifiers.</p> </dd> <dt>SPECIALIZATION_CATEGORY</dt> <dd> <p>Specialization category identifiers.</p> </dd> <dt>TRUST_CENTER</dt> <dd> <p>The single value <code>HAS_TRUST_CENTER</code>, for listings that have a trust center.</p> </dd> </dl>"""
    next_token: NotRequired["capo_marketplace_discovery.types.next_token.NextToken"]
    """<p>If the service returns <code>nextToken</code>, more results are available. The value of <code>nextToken</code> is a unique pagination token for each page. Make the call again with the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. An expired pagination token returns a <code>ValidationException</code>.</p>"""


# --- restJson1 ser/de ---
def serialize_json(value: SearchFacetsInput) -> dict:
    out: dict = {}
    if "locale" in value:
        out["locale"] = value["locale"]
    if "search_text" in value:
        out["searchText"] = value["search_text"]
    if "filters" in value:
        import capo_marketplace_discovery.types.search_filter_list

        out["filters"] = (
            capo_marketplace_discovery.types.search_filter_list.serialize_json(
                value["filters"]
            )
        )
    if "facet_types" in value:
        import capo_marketplace_discovery.types.facet_type_list

        out["facetTypes"] = (
            capo_marketplace_discovery.types.facet_type_list.serialize_json(
                value["facet_types"]
            )
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    return out


def deserialize_json(data: dict) -> SearchFacetsInput:
    out: SearchFacetsInput = {}  # type: ignore[typeddict-item]
    if data.get("locale") is not None:
        out["locale"] = data["locale"]
    if data.get("searchText") is not None:
        out["search_text"] = data["searchText"]
    if data.get("filters") is not None:
        import capo_marketplace_discovery.types.search_filter_list

        out["filters"] = (
            capo_marketplace_discovery.types.search_filter_list.deserialize_json(
                data["filters"]
            )
        )
    if data.get("facetTypes") is not None:
        import capo_marketplace_discovery.types.facet_type_list

        out["facet_types"] = (
            capo_marketplace_discovery.types.facet_type_list.deserialize_json(
                data["facetTypes"]
            )
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    return out

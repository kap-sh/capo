"""Generated from Smithy shape ``com.amazonaws.partnercentralselling#GetCustomerAccountStatisticsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import capo_partnercentral_selling.types.aggregation_request_list
    import capo_partnercentral_selling.types.catalog_identifier
    import capo_partnercentral_selling.types.filter


class GetCustomerAccountStatisticsRequest(TypedDict, closed=True):
    catalog: "capo_partnercentral_selling.types.catalog_identifier.CatalogIdentifier"
    """<p>Specifies the catalog for the request. Valid values:</p> <ul> <li> <p> <code>AWS</code>: Production.</p> </li> <li> <p> <code>Sandbox</code>: Testing environments.</p> </li> </ul>"""
    filter: NotRequired["capo_partnercentral_selling.types.filter.Filter"]
    """<p>Specifies a filter tree that narrows the customer accounts. Each node either combines child filters or compares a single field to a value. If you omit this field, the statistics cover all of your customer accounts.</p>"""
    aggregations: NotRequired[
        "capo_partnercentral_selling.types.aggregation_request_list.AggregationRequestList"
    ]
    """<p>Specifies how to group the customer accounts. Each aggregation returns the number of accounts for each value of a field.</p>"""
    include_missing: NotRequired["bool"]
    """<p>Specifies whether to include a group for customer accounts that have no value for the grouped field.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: GetCustomerAccountStatisticsRequest) -> dict:
    out: dict = {}
    out["Catalog"] = value["catalog"]
    if "filter" in value:
        import capo_partnercentral_selling.types.filter

        out["Filter"] = capo_partnercentral_selling.types.filter.serialize_aws_json_1_0(
            value["filter"]
        )
    if "aggregations" in value:
        import capo_partnercentral_selling.types.aggregation_request_list

        out["Aggregations"] = (
            capo_partnercentral_selling.types.aggregation_request_list.serialize_aws_json_1_0(
                value["aggregations"]
            )
        )
    if "include_missing" in value:
        out["IncludeMissing"] = value["include_missing"]
    return out


def deserialize_aws_json_1_0(data: dict) -> GetCustomerAccountStatisticsRequest:
    out: GetCustomerAccountStatisticsRequest = {}  # type: ignore[typeddict-item]
    if data.get("Catalog") is not None:
        out["catalog"] = data["Catalog"]
    else:
        out["catalog"] = ""
    if data.get("Filter") is not None:
        import capo_partnercentral_selling.types.filter

        out["filter"] = (
            capo_partnercentral_selling.types.filter.deserialize_aws_json_1_0(
                data["Filter"]
            )
        )
    if data.get("Aggregations") is not None:
        import capo_partnercentral_selling.types.aggregation_request_list

        out["aggregations"] = (
            capo_partnercentral_selling.types.aggregation_request_list.deserialize_aws_json_1_0(
                data["Aggregations"]
            )
        )
    if data.get("IncludeMissing") is not None:
        out["include_missing"] = data["IncludeMissing"]
    return out

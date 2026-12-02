"""Generated from Smithy shape ``com.amazonaws.payments#ListFinancialRecordsRequest``."""

from typing import TYPE_CHECKING

from typing_extensions import NotRequired, TypedDict

if TYPE_CHECKING:
    import datetime

    import capo_payments.types.financial_record_sort_field
    import capo_payments.types.financial_record_type_list
    import capo_payments.types.max_results
    import capo_payments.types.pagination_token
    import capo_payments.types.settlement_status_list
    import capo_payments.types.sort_order


class ListFinancialRecordsRequest(TypedDict, closed=True):
    types: "capo_payments.types.financial_record_type_list.FinancialRecordTypeList"
    """<p>The financial record types to return. The following values are valid:</p> <ul> <li> <p> <code>INVOICE</code> – An invoice: a bill from Amazon Web Services. Payments and credit memos applied to the invoice settle it.</p> </li> <li> <p> <code>CREDIT_MEMO</code> – A credit memo: a credit issued to your account, for example for a billing correction or a service credit. Applying it to one or more invoices settles it.</p> </li> </ul>"""
    settlement_statuses: NotRequired[
        "capo_payments.types.settlement_status_list.SettlementStatusList"
    ]
    """<p>The settlement statuses to filter by. <code>OPEN</code> returns records whose <code>status</code> is <code>OUTSTANDING</code> or <code>PROCESSING</code>. <code>CLOSED</code> returns records whose <code>status</code> is <code>SETTLED</code> or <code>CANCELED</code>. When you omit this member, the operation returns records with both settlement statuses.</p>"""
    issued_after: NotRequired["datetime.datetime"]
    """<p>The earliest date and time to return records for, inclusive. The operation returns the records that were issued at or after this time.</p>"""
    issued_before: NotRequired["datetime.datetime"]
    """<p>The latest date and time to return records for, exclusive. The operation returns the records that were issued before this time. When you specify both <code>issuedAfter</code> and <code>issuedBefore</code>, <code>issuedBefore</code> must be later than <code>issuedAfter</code>.</p>"""
    sort_by: NotRequired[
        "capo_payments.types.financial_record_sort_field.FinancialRecordSortField"
    ]
    """<p>The field to sort the results by. The default is <code>ISSUED_AT</code>, the date and time when the record was issued.</p>"""
    sort_order: NotRequired["capo_payments.types.sort_order.SortOrder"]
    """<p>The order to sort the results in. The default is <code>DESCENDING</code>, which returns the newest records first. <code>ASCENDING</code> returns the oldest records first.</p>"""
    next_token: NotRequired["capo_payments.types.pagination_token.PaginationToken"]
    """<p>The pagination token from the <code>nextToken</code> of the previous response. Omit it to get the first page. Tokens expire. If the token is malformed or expired, or doesn't match the original request, the request fails with <code>ValidationException</code> and the reason <code>INVALID_PAGINATION_TOKEN</code>. In that case, start again from the first page.</p>"""
    max_results: NotRequired["capo_payments.types.max_results.MaxResults"]
    """<p>The maximum number of results to return in one page. The default is 100. A page can contain fewer results even when more remain. Use <code>nextToken</code> to find out whether more results are available.</p>"""


# --- awsJson1_0 ser/de ---
def serialize_aws_json_1_0(value: ListFinancialRecordsRequest) -> dict:
    out: dict = {}
    import capo_payments.types.financial_record_type_list

    out["types"] = (
        capo_payments.types.financial_record_type_list.serialize_aws_json_1_0(
            value["types"]
        )
    )
    if "settlement_statuses" in value:
        import capo_payments.types.settlement_status_list

        out["settlementStatuses"] = (
            capo_payments.types.settlement_status_list.serialize_aws_json_1_0(
                value["settlement_statuses"]
            )
        )
    if "issued_after" in value:
        import capo_payments.types._prelude.timestamp

        out["issuedAfter"] = (
            capo_payments.types._prelude.timestamp.serialize_aws_json_1_0(
                value["issued_after"]
            )
        )
    if "issued_before" in value:
        import capo_payments.types._prelude.timestamp

        out["issuedBefore"] = (
            capo_payments.types._prelude.timestamp.serialize_aws_json_1_0(
                value["issued_before"]
            )
        )
    if "sort_by" in value:
        import capo_payments.types.financial_record_sort_field

        out["sortBy"] = (
            capo_payments.types.financial_record_sort_field.serialize_aws_json_1_0(
                value["sort_by"]
            )
        )
    if "sort_order" in value:
        import capo_payments.types.sort_order

        out["sortOrder"] = capo_payments.types.sort_order.serialize_aws_json_1_0(
            value["sort_order"]
        )
    if "next_token" in value:
        out["nextToken"] = value["next_token"]
    if "max_results" in value:
        out["maxResults"] = value["max_results"]
    return out


def deserialize_aws_json_1_0(data: dict) -> ListFinancialRecordsRequest:
    out: ListFinancialRecordsRequest = {}  # type: ignore[typeddict-item]
    if data.get("types") is not None:
        import capo_payments.types.financial_record_type_list

        out["types"] = (
            capo_payments.types.financial_record_type_list.deserialize_aws_json_1_0(
                data["types"]
            )
        )
    else:
        out["types"] = []
    if data.get("settlementStatuses") is not None:
        import capo_payments.types.settlement_status_list

        out["settlement_statuses"] = (
            capo_payments.types.settlement_status_list.deserialize_aws_json_1_0(
                data["settlementStatuses"]
            )
        )
    if data.get("issuedAfter") is not None:
        import capo_payments.types._prelude.timestamp

        out["issued_after"] = (
            capo_payments.types._prelude.timestamp.deserialize_aws_json_1_0(
                data["issuedAfter"]
            )
        )
    if data.get("issuedBefore") is not None:
        import capo_payments.types._prelude.timestamp

        out["issued_before"] = (
            capo_payments.types._prelude.timestamp.deserialize_aws_json_1_0(
                data["issuedBefore"]
            )
        )
    if data.get("sortBy") is not None:
        import capo_payments.types.financial_record_sort_field

        out["sort_by"] = (
            capo_payments.types.financial_record_sort_field.deserialize_aws_json_1_0(
                data["sortBy"]
            )
        )
    if data.get("sortOrder") is not None:
        import capo_payments.types.sort_order

        out["sort_order"] = capo_payments.types.sort_order.deserialize_aws_json_1_0(
            data["sortOrder"]
        )
    if data.get("nextToken") is not None:
        out["next_token"] = data["nextToken"]
    if data.get("maxResults") is not None:
        out["max_results"] = data["maxResults"]
    return out

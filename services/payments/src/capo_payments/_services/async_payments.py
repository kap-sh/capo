"""Generated from Smithy shape ``com.amazonaws.payments#AWSPayments``."""

import datetime
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_payments._auth._signers
import capo_payments._auth._sigv4
from capo_payments._auth._identity import Credentials
from capo_payments._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_payments._auth._zapros_handler import AuthMiddleware
from capo_payments._pagination import resolve_path as _resolve_path
from capo_payments._resources.aws_payments.payment_instrument_resource import (
    AsyncPaymentInstrumentResource,
)
from capo_payments._services._aws_config import aaws_config
from capo_payments._services._pipeline import (
    AsyncInterceptor,
    AsyncOperationOptions,
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    RateLimiter,
    RetryQuota,
    aexecute_pipeline,
    alog_operation,
    arate_limit,
    aretry,
)

if TYPE_CHECKING:
    import capo_payments.types.account_balance
    import capo_payments.types.balance_type
    import capo_payments.types.batch_get_financial_record_request
    import capo_payments.types.batch_get_financial_record_response
    import capo_payments.types.financial_record_identifier
    import capo_payments.types.financial_record_key_list
    import capo_payments.types.financial_record_sort_field
    import capo_payments.types.financial_record_summary
    import capo_payments.types.financial_record_type_list
    import capo_payments.types.get_account_balance_request
    import capo_payments.types.get_account_balance_response
    import capo_payments.types.get_financial_record_request
    import capo_payments.types.get_financial_record_response
    import capo_payments.types.get_payment_instrument_request
    import capo_payments.types.get_payment_instrument_response
    import capo_payments.types.invoice_id
    import capo_payments.types.list_financial_records_request
    import capo_payments.types.list_financial_records_response
    import capo_payments.types.list_payment_instruments_request
    import capo_payments.types.list_payment_instruments_response
    import capo_payments.types.max_results
    import capo_payments.types.pagination_token
    import capo_payments.types.payment_instrument_identifier
    import capo_payments.types.payment_instrument_summary
    import capo_payments.types.settlement_status_list
    import capo_payments.types.sort_order


class AsyncPaymentsClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncPaymentsClient:
    """A client for the ``Payments`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
        region: The value of the ``AWS::Region`` endpoint parameter.
        credentials: AWS credentials for request signing.
        credentials_provider: Provider that resolves AWS credentials. Takes precedence over ``credentials``.
        anonymous: Send requests unsigned, without resolving credentials, even for operations that require authentication.
    """

    def __init__(
        self,
        http_handler: AsyncBaseHandler | None = None,
        operation_interceptors: Iterable[AsyncInterceptor[Any, Any]] | None = None,
        retry_max_attempts: int | None = None,
        retry_mode: Literal["standard", "adaptive"] | None = None,
        use_fips: bool | None = None,
        endpoint: str | None = None,
        region: str | None = None,
        credentials: Credentials | None = None,
        credentials_provider: CredentialsProvider | None = None,
        anonymous: bool | None = None,
    ):
        client = AsyncClient(http_handler)
        # The handler the user gave us, or the default one for this environment.
        # The SDK middlewares wrap it below, and the credential resolvers borrow
        # it for their one-off calls.
        raw_handler = client.handler
        self._client = client.wrap_with_middleware(lambda next: AuthMiddleware(next))
        # One retry quota for all of this client's operations.
        self._retry_quota = RetryQuota()
        # One send-rate limiter too, used when retry_mode is adaptive.
        self._rate_limiter = RateLimiter()
        if credentials is not None and credentials_provider is not None:
            warnings.warn(
                "Both credentials and credentials_provider given; provider takes precedence"
            )
        resolved_credentials_provider: IdentityProvider[Credentials] | None = (
            credentials_provider
        )
        if resolved_credentials_provider is None and credentials is not None:
            resolved_credentials_provider = StaticAwsCredentialsProvider(credentials)
        if resolved_credentials_provider is None and credentials is None:
            resolved_credentials_provider = default_aws_credentials_chain(
                AsyncClient(raw_handler), region=region
            )
        self._config = AsyncPaymentsClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "region": region,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.payment_instrument_resource = AsyncPaymentInstrumentResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncPaymentsClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncPaymentsClientConfig = config_overrides or {}
        interceptors_: list[AsyncInterceptor[Any, Any]] = [
            *overrides.get(
                "operation_interceptors", self._config.get("operation_interceptors", [])
            ),
            aaws_config(),
        ]
        if operation_logging is not None:
            interceptors_.append(alog_operation(operation_logging))
        interceptors_.append(aretry())
        interceptors_.append(arate_limit())
        options_: AsyncOperationOptions = AsyncOperationOptions(
            client=self._client,
            retry_quota=self._retry_quota,
            rate_limiter=self._rate_limiter,
            retry_max_attempts=overrides.get(
                "retry_max_attempts", self._config.get("retry_max_attempts")
            ),
            retry_mode=overrides.get("retry_mode", self._config.get("retry_mode")),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            region=overrides.get("region", self._config.get("region")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def batch_get_financial_record(
        self,
        *,
        keys: "capo_payments.types.financial_record_key_list.FinancialRecordKeyList",
        config_overrides: Optional[AsyncPaymentsClientConfig] = None,
    ) -> "capo_payments.types.batch_get_financial_record_response.BatchGetFinancialRecordResponse":
        """<p>Retrieves up to 100 financial records in one request, including the details that are specific to each record's type. Identify each record by its ID or by its invoice ID. Results can be partial: each key that you request appears once in the response, either as a record in <code>financialRecords</code> or as an error in <code>errors</code>. A key that matches no record on your account is returned in <code>errors</code> and doesn't fail the request. This operation provides strongly consistent reads.</p> <p>To use this operation, you must have Amazon Web Services Identity and Access Management (IAM) permission for both <code>payments:BatchGetFinancialRecord</code> and <code>payments:GetPaymentStatus</code>.</p>

        Args:
            keys (list[capo_payments.types.financial_record_key.FinancialRecordKey]): <p>The keys of the financial records to retrieve. Each key is either the record's ID or its invoice ID.</p>

        Raises:
            capo_payments.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because you don't have sufficient access to perform this operation. Verify that you have the required permissions and try again. This error is also returned, instead of <code>ResourceNotFoundException</code>, when you aren't authorized for the resource, so the response doesn't reveal whether the resource exists.</p>
            capo_payments.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. Retry your request.</p>
            capo_payments.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and try again.</p>
            capo_payments.errors.validation_exception.ValidationException: <p>The request isn't valid. Check <code>reason</code> and <code>fieldList</code> for the cause, correct the request, and try again.</p>
            capo_payments.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke BatchGetFinancialRecord

            >>> await client.batch_get_financial_record(keys=[{'identifier': 'INV-1234-5678-9012-3456'}, {'invoiceIdentifier': '999999999999'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_payments.types.batch_get_financial_record_request.BatchGetFinancialRecordRequest]",
        ) -> AsyncOperationResponse[
            "capo_payments.types.batch_get_financial_record_response.BatchGetFinancialRecordResponse"
        ]:
            import capo_payments._operations.aws_payments.batch_get_financial_record

            (
                output,
                http_response,
            ) = await capo_payments._operations.aws_payments.batch_get_financial_record.async_batch_get_financial_record(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("BatchGetFinancialRecord")
        )
        input_: capo_payments.types.batch_get_financial_record_request.BatchGetFinancialRecordRequest = {
            "keys": keys
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_account_balance(
        self,
        *,
        balance_type: "capo_payments.types.balance_type.BalanceType",
        config_overrides: Optional[AsyncPaymentsClientConfig] = None,
        next_token: Optional[
            "capo_payments.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_payments.types.max_results.MaxResults"] = None,
    ) -> "capo_payments.types.get_account_balance_response.GetAccountBalanceResponse":
        """<p>Retrieves one balance of your account, selected by balance type, as one amount for each merchant of record and currency. Each amount is the sum of the outstanding balances of your invoices or credit memos that have the status <code>OUTSTANDING</code>. Amounts are never added together across merchants of record or currencies. This operation is eventually consistent. Results are paginated. Use <code>nextToken</code> to retrieve more results.</p> <p>To use this operation, you must have Amazon Web Services Identity and Access Management (IAM) permission for both <code>payments:GetAccountBalance</code> and <code>payments:GetPaymentStatus</code>.</p>

        Args:
            balance_type (capo_payments.types.balance_type.BalanceType): <p>The balance to retrieve. You can specify only one balance type in a single request. Each balance adds up the <code>outstanding</code> balance of the records that have the status <code>OUTSTANDING</code>. A record that is <code>PROCESSING</code>, <code>SETTLED</code>, or <code>CANCELED</code> isn't included, even when part of its amount is outstanding. The following values are valid:</p> <ul> <li> <p> <code>INVOICES_DUE</code> – The outstanding balance of your <code>OUTSTANDING</code> invoices that aren't past their due date, where <code>dueStatus</code> is <code>DUE</code>.</p> </li> <li> <p> <code>INVOICES_PAST_DUE</code> – The outstanding balance of your <code>OUTSTANDING</code> invoices that are past their due date, where <code>dueStatus</code> is <code>PAST_DUE</code>.</p> </li> <li> <p> <code>OUTSTANDING_CREDIT_MEMOS</code> – The outstanding balance of your <code>OUTSTANDING</code> credit memos: the credit that isn't yet applied to an invoice.</p> </li> </ul>
            next_token (str, optional): <p>The pagination token from the <code>nextToken</code> of the previous response. Omit it to get the first page. Tokens expire. If the token is malformed or expired, or doesn't match the original request, the request fails with <code>ValidationException</code> and the reason <code>INVALID_PAGINATION_TOKEN</code>. In that case, start again from the first page.</p>
            max_results (int, optional): <p>The maximum number of results to return in one page. The default is 100. A page can contain fewer results even when more remain. Use <code>nextToken</code> to find out whether more results are available.</p>

        Raises:
            capo_payments.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because you don't have sufficient access to perform this operation. Verify that you have the required permissions and try again. This error is also returned, instead of <code>ResourceNotFoundException</code>, when you aren't authorized for the resource, so the response doesn't reveal whether the resource exists.</p>
            capo_payments.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. Retry your request.</p>
            capo_payments.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and try again.</p>
            capo_payments.errors.validation_exception.ValidationException: <p>The request isn't valid. Check <code>reason</code> and <code>fieldList</code> for the cause, correct the request, and try again.</p>
            capo_payments.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke GetAccountBalance

            >>> await client.get_account_balance(balance_type='INVOICES_PAST_DUE')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_payments.types.get_account_balance_request.GetAccountBalanceRequest]",
        ) -> AsyncOperationResponse[
            "capo_payments.types.get_account_balance_response.GetAccountBalanceResponse"
        ]:
            import capo_payments._operations.aws_payments.get_account_balance

            (
                output,
                http_response,
            ) = await capo_payments._operations.aws_payments.get_account_balance.async_get_account_balance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetAccountBalance")
        )
        input_: capo_payments.types.get_account_balance_request.GetAccountBalanceRequest = {
            "balance_type": balance_type
        }
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_get_account_balance(
        self,
        *,
        balance_type: "capo_payments.types.balance_type.BalanceType",
        config_overrides: Optional[AsyncPaymentsClientConfig] = None,
        next_token: Optional[
            "capo_payments.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_payments.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_payments.types.account_balance.AccountBalance]":
        _token = next_token
        while True:
            _response = await self.get_account_balance(
                config_overrides=config_overrides,
                balance_type=balance_type,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("account_balances",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def get_financial_record(
        self,
        *,
        config_overrides: Optional[AsyncPaymentsClientConfig] = None,
        identifier: Optional[
            "capo_payments.types.financial_record_identifier.FinancialRecordIdentifier"
        ] = None,
        invoice_identifier: Optional["capo_payments.types.invoice_id.InvoiceId"] = None,
    ) -> "capo_payments.types.get_financial_record_response.GetFinancialRecordResponse":
        """<p>Retrieves a single financial record, including the details that are specific to its type. Specify exactly one of the following:</p> <ul> <li> <p>The ID that Amazon Web Services Payments issued for the record, in <code>identifier</code>.</p> </li> <li> <p>The invoice ID that Amazon Web Services Invoicing issued for an invoice or a credit memo, in <code>invoiceIdentifier</code>.</p> </li> </ul> <p>If you specify both or neither, the request fails with <code>ValidationException</code>. If no record on your account matches, the request fails with <code>ResourceNotFoundException</code>.</p> <p>This operation provides strongly consistent reads.</p> <p>To use this operation, you must have Amazon Web Services Identity and Access Management (IAM) permission for both <code>payments:GetFinancialRecord</code> and <code>payments:GetPaymentStatus</code>.</p>

        Args:
            identifier (str, optional): <p>The ID that Amazon Web Services Payments issued for the financial record, as returned in <code>id</code>.</p>
            invoice_identifier (str, optional): <p>The invoice ID that Amazon Web Services Invoicing issued for an invoice or a credit memo. The operation returns the record that has this invoice ID.</p>

        Raises:
            capo_payments.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because you don't have sufficient access to perform this operation. Verify that you have the required permissions and try again. This error is also returned, instead of <code>ResourceNotFoundException</code>, when you aren't authorized for the resource, so the response doesn't reveal whether the resource exists.</p>
            capo_payments.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. Retry your request.</p>
            capo_payments.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource couldn't be found. Verify that the resource ID is correct. This error is returned only when you're authorized for the resource.</p>
            capo_payments.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and try again.</p>
            capo_payments.errors.validation_exception.ValidationException: <p>The request isn't valid. Check <code>reason</code> and <code>fieldList</code> for the cause, correct the request, and try again.</p>
            capo_payments.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke GetFinancialRecord

            >>> await client.get_financial_record(identifier='INV-1234-5678-9012-3456')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_payments.types.get_financial_record_request.GetFinancialRecordRequest]",
        ) -> AsyncOperationResponse[
            "capo_payments.types.get_financial_record_response.GetFinancialRecordResponse"
        ]:
            import capo_payments._operations.aws_payments.get_financial_record

            (
                output,
                http_response,
            ) = await capo_payments._operations.aws_payments.get_financial_record.async_get_financial_record(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetFinancialRecord")
        )
        input_: capo_payments.types.get_financial_record_request.GetFinancialRecordRequest = {}
        if identifier is not None:
            input_["identifier"] = identifier
        if invoice_identifier is not None:
            input_["invoice_identifier"] = invoice_identifier

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_payment_instrument(
        self,
        *,
        identifier: "capo_payments.types.payment_instrument_identifier.PaymentInstrumentIdentifier",
        config_overrides: Optional[AsyncPaymentsClientConfig] = None,
    ) -> "capo_payments.types.get_payment_instrument_response.GetPaymentInstrumentResponse":
        """<p>Retrieves a payment instrument on your account, including the details that are specific to its payment method, such as a card's last four digits. Identify the instrument by its Amazon Resource Name (ARN) or by its ID. <code>ListPaymentInstruments</code> returns both.</p> <p>To use this operation, you must have Amazon Web Services Identity and Access Management (IAM) permission for <code>payments:GetPaymentInstrument</code>. You can scope this permission to the instrument's ARN.</p>

        Args:
            identifier (str): <p>The instrument to retrieve. Specify one of the following:</p> <ul> <li> <p>The Amazon Resource Name (ARN) of the instrument, as <code>ListPaymentInstruments</code> returns in <code>arn</code>. The ARN must be for an instrument on your account.</p> </li> <li> <p>The ID of the instrument, as <code>ListPaymentInstruments</code> returns in <code>id</code>.</p> </li> </ul>

        Raises:
            capo_payments.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because you don't have sufficient access to perform this operation. Verify that you have the required permissions and try again. This error is also returned, instead of <code>ResourceNotFoundException</code>, when you aren't authorized for the resource, so the response doesn't reveal whether the resource exists.</p>
            capo_payments.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. Retry your request.</p>
            capo_payments.errors.resource_not_found_exception.ResourceNotFoundException: <p>The requested resource couldn't be found. Verify that the resource ID is correct. This error is returned only when you're authorized for the resource.</p>
            capo_payments.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and try again.</p>
            capo_payments.errors.validation_exception.ValidationException: <p>The request isn't valid. Check <code>reason</code> and <code>fieldList</code> for the cause, correct the request, and try again.</p>
            capo_payments.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke GetPaymentInstrument

            >>> await client.get_payment_instrument(identifier='arn:aws:payments::123456789012:payment-instrument:1a2b3c4d-5e6f-7a8b-9c0d-111122223333')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_payments.types.get_payment_instrument_request.GetPaymentInstrumentRequest]",
        ) -> AsyncOperationResponse[
            "capo_payments.types.get_payment_instrument_response.GetPaymentInstrumentResponse"
        ]:
            import capo_payments._operations.aws_payments.get_payment_instrument

            (
                output,
                http_response,
            ) = await capo_payments._operations.aws_payments.get_payment_instrument.async_get_payment_instrument(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_payments.types.get_payment_instrument_response.GetPaymentInstrumentResponse",
        ) -> dict[str, Any]:
            import capo_payments.types.get_payment_instrument_response

            return (
                capo_payments.types.get_payment_instrument_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetPaymentInstrument", redact_output=_redact_output),
        )
        input_: capo_payments.types.get_payment_instrument_request.GetPaymentInstrumentRequest = {
            "identifier": identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_financial_records(
        self,
        *,
        types: "capo_payments.types.financial_record_type_list.FinancialRecordTypeList",
        config_overrides: Optional[AsyncPaymentsClientConfig] = None,
        settlement_statuses: Optional[
            "capo_payments.types.settlement_status_list.SettlementStatusList"
        ] = None,
        issued_after: Optional[datetime.datetime] = None,
        issued_before: Optional[datetime.datetime] = None,
        sort_by: Optional[
            "capo_payments.types.financial_record_sort_field.FinancialRecordSortField"
        ] = None,
        sort_order: Optional["capo_payments.types.sort_order.SortOrder"] = None,
        next_token: Optional[
            "capo_payments.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_payments.types.max_results.MaxResults"] = None,
    ) -> "capo_payments.types.list_financial_records_response.ListFinancialRecordsResponse":
        """<p>Lists the financial records on your account, with the newest first by default. A financial record is an invoice or a credit memo. You must specify at least one record type in <code>types</code>. You can narrow the results further by settlement status and issue date. This operation returns summaries. To get the details that are specific to a record's type, use <code>GetFinancialRecord</code> or <code>BatchGetFinancialRecord</code>. Results are paginated. Use <code>nextToken</code> to retrieve more results.</p> <p>To use this operation, you must have Amazon Web Services Identity and Access Management (IAM) permission for both <code>payments:ListFinancialRecords</code> and <code>payments:GetPaymentStatus</code>.</p>

        Args:
            types (list[capo_payments.types.financial_record_type.FinancialRecordType]): <p>The financial record types to return. The following values are valid:</p> <ul> <li> <p> <code>INVOICE</code> – An invoice: a bill from Amazon Web Services. Payments and credit memos applied to the invoice settle it.</p> </li> <li> <p> <code>CREDIT_MEMO</code> – A credit memo: a credit issued to your account, for example for a billing correction or a service credit. Applying it to one or more invoices settles it.</p> </li> </ul>
            settlement_statuses (list[capo_payments.types.settlement_status.SettlementStatus], optional): <p>The settlement statuses to filter by. <code>OPEN</code> returns records whose <code>status</code> is <code>OUTSTANDING</code> or <code>PROCESSING</code>. <code>CLOSED</code> returns records whose <code>status</code> is <code>SETTLED</code> or <code>CANCELED</code>. When you omit this member, the operation returns records with both settlement statuses.</p>
            issued_after (datetime.datetime, optional): <p>The earliest date and time to return records for, inclusive. The operation returns the records that were issued at or after this time.</p>
            issued_before (datetime.datetime, optional): <p>The latest date and time to return records for, exclusive. The operation returns the records that were issued before this time. When you specify both <code>issuedAfter</code> and <code>issuedBefore</code>, <code>issuedBefore</code> must be later than <code>issuedAfter</code>.</p>
            sort_by (capo_payments.types.financial_record_sort_field.FinancialRecordSortField, optional): <p>The field to sort the results by. The default is <code>ISSUED_AT</code>, the date and time when the record was issued.</p>
            sort_order (capo_payments.types.sort_order.SortOrder, optional): <p>The order to sort the results in. The default is <code>DESCENDING</code>, which returns the newest records first. <code>ASCENDING</code> returns the oldest records first.</p>
            next_token (str, optional): <p>The pagination token from the <code>nextToken</code> of the previous response. Omit it to get the first page. Tokens expire. If the token is malformed or expired, or doesn't match the original request, the request fails with <code>ValidationException</code> and the reason <code>INVALID_PAGINATION_TOKEN</code>. In that case, start again from the first page.</p>
            max_results (int, optional): <p>The maximum number of results to return in one page. The default is 100. A page can contain fewer results even when more remain. Use <code>nextToken</code> to find out whether more results are available.</p>

        Raises:
            capo_payments.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because you don't have sufficient access to perform this operation. Verify that you have the required permissions and try again. This error is also returned, instead of <code>ResourceNotFoundException</code>, when you aren't authorized for the resource, so the response doesn't reveal whether the resource exists.</p>
            capo_payments.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. Retry your request.</p>
            capo_payments.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and try again.</p>
            capo_payments.errors.validation_exception.ValidationException: <p>The request isn't valid. Check <code>reason</code> and <code>fieldList</code> for the cause, correct the request, and try again.</p>
            capo_payments.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListFinancialRecords

            >>> await client.list_financial_records(types=['INVOICE'], settlement_statuses=['CLOSED'], sort_by='ISSUED_AT', sort_order='DESCENDING', max_results=5)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_payments.types.list_financial_records_request.ListFinancialRecordsRequest]",
        ) -> AsyncOperationResponse[
            "capo_payments.types.list_financial_records_response.ListFinancialRecordsResponse"
        ]:
            import capo_payments._operations.aws_payments.list_financial_records

            (
                output,
                http_response,
            ) = await capo_payments._operations.aws_payments.list_financial_records.async_list_financial_records(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListFinancialRecords")
        )
        input_: capo_payments.types.list_financial_records_request.ListFinancialRecordsRequest = {
            "types": types
        }
        if settlement_statuses is not None:
            input_["settlement_statuses"] = settlement_statuses
        if issued_after is not None:
            input_["issued_after"] = issued_after
        if issued_before is not None:
            input_["issued_before"] = issued_before
        if sort_by is not None:
            input_["sort_by"] = sort_by
        if sort_order is not None:
            input_["sort_order"] = sort_order
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_financial_records(
        self,
        *,
        types: "capo_payments.types.financial_record_type_list.FinancialRecordTypeList",
        config_overrides: Optional[AsyncPaymentsClientConfig] = None,
        settlement_statuses: Optional[
            "capo_payments.types.settlement_status_list.SettlementStatusList"
        ] = None,
        issued_after: Optional[datetime.datetime] = None,
        issued_before: Optional[datetime.datetime] = None,
        sort_by: Optional[
            "capo_payments.types.financial_record_sort_field.FinancialRecordSortField"
        ] = None,
        sort_order: Optional["capo_payments.types.sort_order.SortOrder"] = None,
        next_token: Optional[
            "capo_payments.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_payments.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_payments.types.financial_record_summary.FinancialRecordSummary]":
        _token = next_token
        while True:
            _response = await self.list_financial_records(
                config_overrides=config_overrides,
                types=types,
                settlement_statuses=settlement_statuses,
                issued_after=issued_after,
                issued_before=issued_before,
                sort_by=sort_by,
                sort_order=sort_order,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("financial_record_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def list_payment_instruments(
        self,
        *,
        config_overrides: Optional[AsyncPaymentsClientConfig] = None,
        next_token: Optional[
            "capo_payments.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_payments.types.max_results.MaxResults"] = None,
    ) -> "capo_payments.types.list_payment_instruments_response.ListPaymentInstrumentsResponse":
        """<p>Lists the payment instruments on your account. This operation returns summaries. To get the details that are specific to an instrument's payment method, use <code>GetPaymentInstrument</code>. Results are paginated. Use <code>nextToken</code> to retrieve more results.</p> <p>To use this operation, you must have Amazon Web Services Identity and Access Management (IAM) permission for <code>payments:ListPaymentInstruments</code>.</p>

        Args:
            next_token (str, optional): <p>The pagination token from the <code>nextToken</code> of the previous response. Omit it to get the first page. Tokens expire. If the token is malformed or expired, or doesn't match the original request, the request fails with <code>ValidationException</code> and the reason <code>INVALID_PAGINATION_TOKEN</code>. In that case, start again from the first page.</p>
            max_results (int, optional): <p>The maximum number of payment instruments to return in one page. The default is 25. A page can contain fewer payment instruments even when more remain. Use <code>nextToken</code> to find out whether more payment instruments are available.</p>

        Raises:
            capo_payments.errors.access_denied_exception.AccessDeniedException: <p>The request is denied because you don't have sufficient access to perform this operation. Verify that you have the required permissions and try again. This error is also returned, instead of <code>ResourceNotFoundException</code>, when you aren't authorized for the resource, so the response doesn't reveal whether the resource exists.</p>
            capo_payments.errors.internal_server_exception.InternalServerException: <p>The request processing failed because of an unknown error, exception, or failure. Retry your request.</p>
            capo_payments.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling. Reduce the frequency of your requests and try again.</p>
            capo_payments.errors.validation_exception.ValidationException: <p>The request isn't valid. Check <code>reason</code> and <code>fieldList</code> for the cause, correct the request, and try again.</p>
            capo_payments.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            Invoke ListPaymentInstruments

            >>> await client.list_payment_instruments(max_results=5)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_payments.types.list_payment_instruments_request.ListPaymentInstrumentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_payments.types.list_payment_instruments_response.ListPaymentInstrumentsResponse"
        ]:
            import capo_payments._operations.aws_payments.list_payment_instruments

            (
                output,
                http_response,
            ) = await capo_payments._operations.aws_payments.list_payment_instruments.async_list_payment_instruments(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListPaymentInstruments")
        )
        input_: capo_payments.types.list_payment_instruments_request.ListPaymentInstrumentsRequest = {}
        if next_token is not None:
            input_["next_token"] = next_token
        if max_results is not None:
            input_["max_results"] = max_results

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_payment_instruments(
        self,
        *,
        config_overrides: Optional[AsyncPaymentsClientConfig] = None,
        next_token: Optional[
            "capo_payments.types.pagination_token.PaginationToken"
        ] = None,
        max_results: Optional["capo_payments.types.max_results.MaxResults"] = None,
    ) -> "AsyncIterator[capo_payments.types.payment_instrument_summary.PaymentInstrumentSummary]":
        _token = next_token
        while True:
            _response = await self.list_payment_instruments(
                config_overrides=config_overrides,
                next_token=_token,
                max_results=max_results,
            )
            _page = _resolve_path(_response, ("payment_instrument_summaries",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()

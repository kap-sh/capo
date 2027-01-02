"""Generated from Smithy shape ``com.amazonaws.account#Account``."""

import uuid
import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_account._auth._signers
import capo_account._auth._sigv4
from capo_account._auth._identity import Credentials
from capo_account._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_account._auth._zapros_handler import AuthMiddleware
from capo_account._pagination import resolve_path as _resolve_path
from capo_account._resources.account.account_name_resource import (
    AsyncAccountNameResource,
)
from capo_account._resources.account.alternate_contact_resource import (
    AsyncAlternateContactResource,
)
from capo_account._resources.account.commercial_to_gov_cloud_gateway_resource import (
    AsyncCommercialToGovCloudGatewayResource,
)
from capo_account._resources.account.contact_information_resource import (
    AsyncContactInformationResource,
)
from capo_account._resources.account.mpa_configuration_resource import (
    AsyncMpaConfigurationResource,
)
from capo_account._resources.account.phone_number_verification_resource import (
    AsyncPhoneNumberVerificationResource,
)
from capo_account._resources.account.primary_email_resource import (
    AsyncPrimaryEmailResource,
)
from capo_account._resources.account.region_opt_resource import AsyncRegionOptResource
from capo_account._services._aws_config import aaws_config
from capo_account._services._pipeline import (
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
    import capo_account.types.accept_primary_email_update_request
    import capo_account.types.accept_primary_email_update_response
    import capo_account.types.account_id
    import capo_account.types.account_name
    import capo_account.types.alternate_contact_type
    import capo_account.types.contact_information
    import capo_account.types.delete_alternate_contact_request
    import capo_account.types.delete_mpa_configuration_request
    import capo_account.types.delete_mpa_configuration_response
    import capo_account.types.disable_region_request
    import capo_account.types.email_address
    import capo_account.types.enable_region_request
    import capo_account.types.get_account_information_request
    import capo_account.types.get_account_information_response
    import capo_account.types.get_alternate_contact_request
    import capo_account.types.get_alternate_contact_response
    import capo_account.types.get_contact_information_request
    import capo_account.types.get_contact_information_response
    import capo_account.types.get_gov_cloud_account_information_request
    import capo_account.types.get_gov_cloud_account_information_response
    import capo_account.types.get_mpa_configuration_request
    import capo_account.types.get_mpa_configuration_response
    import capo_account.types.get_primary_email_request
    import capo_account.types.get_primary_email_response
    import capo_account.types.get_primary_email_update_status_request
    import capo_account.types.get_primary_email_update_status_response
    import capo_account.types.get_region_opt_status_request
    import capo_account.types.get_region_opt_status_response
    import capo_account.types.list_regions_request
    import capo_account.types.list_regions_response
    import capo_account.types.mpa_approval_team_arn
    import capo_account.types.name
    import capo_account.types.otp
    import capo_account.types.phone_number
    import capo_account.types.primary_email_address
    import capo_account.types.protected_actions_version
    import capo_account.types.put_account_name_request
    import capo_account.types.put_alternate_contact_request
    import capo_account.types.put_contact_information_request
    import capo_account.types.put_mpa_configuration_request
    import capo_account.types.put_mpa_configuration_response
    import capo_account.types.region
    import capo_account.types.region_name
    import capo_account.types.region_opt_status_list
    import capo_account.types.requester_comment
    import capo_account.types.send_phone_number_verification_request
    import capo_account.types.send_phone_number_verification_response
    import capo_account.types.start_primary_email_update_request
    import capo_account.types.start_primary_email_update_response
    import capo_account.types.title
    import capo_account.types.verify_phone_number_request
    import capo_account.types.verify_phone_number_response


class AsyncAccountClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncAccountClient:
    """A client for the ``Account`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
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
        use_dual_stack: bool | None = None,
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
        self._config = AsyncAccountClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "region": region,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

        # resources
        self.account_name_resource = AsyncAccountNameResource(self)
        self.alternate_contact_resource = AsyncAlternateContactResource(self)
        self.commercial_to_gov_cloud_gateway_resource = (
            AsyncCommercialToGovCloudGatewayResource(self)
        )
        self.contact_information_resource = AsyncContactInformationResource(self)
        self.mpa_configuration_resource = AsyncMpaConfigurationResource(self)
        self.phone_number_verification_resource = AsyncPhoneNumberVerificationResource(
            self
        )
        self.primary_email_resource = AsyncPrimaryEmailResource(self)
        self.region_opt_resource = AsyncRegionOptResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncAccountClientConfig = config_overrides or {}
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
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            region=overrides.get("region", self._config.get("region")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def put_account_name(
        self,
        *,
        account_name: "capo_account.types.account_name.AccountName",
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> None:
        """<p>Updates the account name of the specified account. To use this API, IAM principals must have the <code>account:PutAccountName</code> IAM permission. </p>

        Args:
            account_name (str): <p>The name of the account.</p>
            account_id (str, optional): <p>Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.</p> <p>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.</p> <p>To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated administrator</a> account assigned.</p> <note> <p>The management account can't specify its own <code>AccountId</code>; it must call the operation in standalone context by not including the <code>AccountId</code> parameter.</p> </note> <p>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.put_account_name_request.PutAccountNameRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_account._operations.account.put_account_name

            (
                output,
                http_response,
            ) = await capo_account._operations.account.put_account_name.async_put_account_name(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.put_account_name_request.PutAccountNameRequest",
        ) -> dict[str, Any]:
            import capo_account.types.put_account_name_request

            return capo_account.types.put_account_name_request._redact_sensitive(input_)

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("PutAccountName", redact_input=_redact_input),
        )
        input_: capo_account.types.put_account_name_request.PutAccountNameRequest = {
            "account_name": account_name
        }
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_account_information(
        self,
        *,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.get_account_information_response.GetAccountInformationResponse":
        """<p>Retrieves information about the specified account including its account name, account ID, account creation date and time, and account state. To use this API, an IAM user or role must have the <code>account:GetAccountInformation</code> IAM permission. </p>

        Args:
            account_id (str, optional): <p>Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.</p> <p>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.</p> <p>To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated administrator</a> account assigned.</p> <note> <p>The management account can't specify its own <code>AccountId</code>; it must call the operation in standalone context by not including the <code>AccountId</code> parameter.</p> </note> <p>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.get_account_information_request.GetAccountInformationRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.get_account_information_response.GetAccountInformationResponse"
        ]:
            import capo_account._operations.account.get_account_information

            (
                output,
                http_response,
            ) = await capo_account._operations.account.get_account_information.async_get_account_information(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_account.types.get_account_information_response.GetAccountInformationResponse",
        ) -> dict[str, Any]:
            import capo_account.types.get_account_information_response

            return (
                capo_account.types.get_account_information_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAccountInformation", redact_output=_redact_output),
        )
        input_: capo_account.types.get_account_information_request.GetAccountInformationRequest = {}
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_alternate_contact(
        self,
        *,
        name: "capo_account.types.name.Name",
        title: "capo_account.types.title.Title",
        email_address: "capo_account.types.email_address.EmailAddress",
        phone_number: "capo_account.types.phone_number.PhoneNumber",
        alternate_contact_type: "capo_account.types.alternate_contact_type.AlternateContactType",
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> None:
        """<p>Modifies the specified alternate contact attached to an Amazon Web Services account.</p> <p>For complete details about how to use the alternate contact operations, see <a href="https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-contact-alternate.html">Update the alternate contacts for your Amazon Web Services account</a>.</p> <note> <p>Before you can update the alternate contact information for an Amazon Web Services account that is managed by Organizations, you must first enable integration between Amazon Web Services Account Management and Organizations. For more information, see <a href="https://docs.aws.amazon.com/accounts/latest/reference/using-orgs-trusted-access.html">Enable trusted access for Amazon Web Services Account Management</a>.</p> </note>

        Args:
            name (str): <p>Specifies a name for the alternate contact.</p>
            title (str): <p>Specifies a title for the alternate contact.</p>
            email_address (str): <p>Specifies an email address for the alternate contact. </p>
            phone_number (str): <p>Specifies a phone number for the alternate contact.</p>
            alternate_contact_type (str): <p>Specifies which alternate contact you want to create or update.</p>
            account_id (str, optional): <p>Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.</p> <p>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.</p> <p>To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated administrator</a> account assigned.</p> <note> <p>The management account can't specify its own <code>AccountId</code>; it must call the operation in standalone context by not including the <code>AccountId</code> parameter.</p> </note> <p>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.put_alternate_contact_request.PutAlternateContactRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_account._operations.account.put_alternate_contact

            (
                output,
                http_response,
            ) = await capo_account._operations.account.put_alternate_contact.async_put_alternate_contact(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.put_alternate_contact_request.PutAlternateContactRequest",
        ) -> dict[str, Any]:
            import capo_account.types.put_alternate_contact_request

            return capo_account.types.put_alternate_contact_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("PutAlternateContact", redact_input=_redact_input),
        )
        input_: capo_account.types.put_alternate_contact_request.PutAlternateContactRequest = {
            "name": name,
            "title": title,
            "email_address": email_address,
            "phone_number": phone_number,
            "alternate_contact_type": alternate_contact_type,
        }
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_alternate_contact(
        self,
        *,
        alternate_contact_type: "capo_account.types.alternate_contact_type.AlternateContactType",
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> (
        "capo_account.types.get_alternate_contact_response.GetAlternateContactResponse"
    ):
        """<p>Retrieves the specified alternate contact attached to an Amazon Web Services account.</p> <p>For complete details about how to use the alternate contact operations, see <a href="https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-contact-alternate.html">Update the alternate contacts for your Amazon Web Services account</a>.</p> <note> <p>Before you can update the alternate contact information for an Amazon Web Services account that is managed by Organizations, you must first enable integration between Amazon Web Services Account Management and Organizations. For more information, see <a href="https://docs.aws.amazon.com/accounts/latest/reference/using-orgs-trusted-access.html">Enable trusted access for Amazon Web Services Account Management</a>.</p> </note>

        Args:
            alternate_contact_type (str): <p>Specifies which alternate contact you want to retrieve.</p>
            account_id (str, optional): <p>Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.</p> <p>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.</p> <p>To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated administrator</a> account assigned.</p> <note> <p>The management account can't specify its own <code>AccountId</code>; it must call the operation in standalone context by not including the <code>AccountId</code> parameter.</p> </note> <p>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.get_alternate_contact_request.GetAlternateContactRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.get_alternate_contact_response.GetAlternateContactResponse"
        ]:
            import capo_account._operations.account.get_alternate_contact

            (
                output,
                http_response,
            ) = await capo_account._operations.account.get_alternate_contact.async_get_alternate_contact(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_account.types.get_alternate_contact_response.GetAlternateContactResponse",
        ) -> dict[str, Any]:
            import capo_account.types.get_alternate_contact_response

            return capo_account.types.get_alternate_contact_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetAlternateContact", redact_output=_redact_output),
        )
        input_: capo_account.types.get_alternate_contact_request.GetAlternateContactRequest = {
            "alternate_contact_type": alternate_contact_type
        }
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_alternate_contact(
        self,
        *,
        alternate_contact_type: "capo_account.types.alternate_contact_type.AlternateContactType",
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> None:
        """<p>Deletes the specified alternate contact from an Amazon Web Services account.</p> <p>For complete details about how to use the alternate contact operations, see <a href="https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-contact-alternate.html">Update the alternate contacts for your Amazon Web Services account</a>.</p> <note> <p>Before you can update the alternate contact information for an Amazon Web Services account that is managed by Organizations, you must first enable integration between Amazon Web Services Account Management and Organizations. For more information, see <a href="https://docs.aws.amazon.com/accounts/latest/reference/using-orgs-trusted-access.html">Enable trusted access for Amazon Web Services Account Management</a>.</p> </note>

        Args:
            alternate_contact_type (str): <p>Specifies which of the alternate contacts to delete. </p>
            account_id (str, optional): <p>Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.</p> <p>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.</p> <p>To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated administrator</a> account assigned.</p> <note> <p>The management account can't specify its own <code>AccountId</code>; it must call the operation in standalone context by not including the <code>AccountId</code> parameter.</p> </note> <p>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.delete_alternate_contact_request.DeleteAlternateContactRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_account._operations.account.delete_alternate_contact

            (
                output,
                http_response,
            ) = await capo_account._operations.account.delete_alternate_contact.async_delete_alternate_contact(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteAlternateContact")
        )
        input_: capo_account.types.delete_alternate_contact_request.DeleteAlternateContactRequest = {
            "alternate_contact_type": alternate_contact_type
        }
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_gov_cloud_account_information(
        self,
        *,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        standard_account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.get_gov_cloud_account_information_response.GetGovCloudAccountInformationResponse":
        """<p>Retrieves information about the GovCloud account linked to the specified standard account (if it exists) including the GovCloud account ID and state. To use this API, an IAM user or role must have the <code>account:GetGovCloudAccountInformation</code> IAM permission. </p>

        Args:
            standard_account_id (str, optional): <p>Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.</p> <p>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.</p> <p>To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated administrator</a> account assigned.</p> <note> <p>The management account can't specify its own <code>AccountId</code>; it must call the operation in standalone context by not including the <code>AccountId</code> parameter.</p> </note> <p>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.resource_unavailable_exception.ResourceUnavailableException: <p>The operation failed because it specified a resource that is not currently available.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.get_gov_cloud_account_information_request.GetGovCloudAccountInformationRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.get_gov_cloud_account_information_response.GetGovCloudAccountInformationResponse"
        ]:
            import capo_account._operations.account.get_gov_cloud_account_information

            (
                output,
                http_response,
            ) = await capo_account._operations.account.get_gov_cloud_account_information.async_get_gov_cloud_account_information(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetGovCloudAccountInformation")
        )
        input_: capo_account.types.get_gov_cloud_account_information_request.GetGovCloudAccountInformationRequest = {}
        if standard_account_id is not None:
            input_["standard_account_id"] = standard_account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_contact_information(
        self,
        *,
        contact_information: "capo_account.types.contact_information.ContactInformation",
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> None:
        """<p>Updates the primary contact information of an Amazon Web Services account.</p> <p>Changing the phone number doesn't send a verification code. To verify the new phone number, call <a>SendPhoneNumberVerification</a>.</p> <p>For complete details about how to use the primary contact operations, see <a href="https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-contact-primary.html">Update the primary contact for your Amazon Web Services account</a>.</p>

        Args:
            contact_information (capo_account.types.contact_information.ContactInformation): <p>Contains the details of the primary contact information associated with an Amazon Web Services account.</p>
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. If you don't specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated administrator</a> account assigned.</p> <note> <p>The management account can't specify its own <code>AccountId</code>. It must call the operation in standalone context by not including the <code>AccountId</code> parameter.</p> </note> <p>To call this operation on an account that is not a member of an organization, don't specify this parameter. Instead, call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.put_contact_information_request.PutContactInformationRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_account._operations.account.put_contact_information

            (
                output,
                http_response,
            ) = await capo_account._operations.account.put_contact_information.async_put_contact_information(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.put_contact_information_request.PutContactInformationRequest",
        ) -> dict[str, Any]:
            import capo_account.types.put_contact_information_request

            return capo_account.types.put_contact_information_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("PutContactInformation", redact_input=_redact_input),
        )
        input_: capo_account.types.put_contact_information_request.PutContactInformationRequest = {
            "contact_information": contact_information
        }
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_contact_information(
        self,
        *,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.get_contact_information_response.GetContactInformationResponse":
        """<p>Retrieves the primary contact information of an Amazon Web Services account.</p> <p>For complete details about how to use the primary contact operations, see <a href="https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-contact-primary.html">Update the primary contact for your Amazon Web Services account</a>.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. If you don't specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <note> <p>The management account can't specify its own <code>AccountId</code>. It must call the operation in standalone context by not including the <code>AccountId</code> parameter.</p> </note> <p>To call this operation on an account that is not a member of an organization, don't specify this parameter. Instead, call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.get_contact_information_request.GetContactInformationRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.get_contact_information_response.GetContactInformationResponse"
        ]:
            import capo_account._operations.account.get_contact_information

            (
                output,
                http_response,
            ) = await capo_account._operations.account.get_contact_information.async_get_contact_information(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_account.types.get_contact_information_response.GetContactInformationResponse",
        ) -> dict[str, Any]:
            import capo_account.types.get_contact_information_response

            return (
                capo_account.types.get_contact_information_response._redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetContactInformation", redact_output=_redact_output),
        )
        input_: capo_account.types.get_contact_information_request.GetContactInformationRequest = {}
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_mpa_configuration(
        self,
        *,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        client_token: Optional[str] = None,
        requester_comment: Optional[
            "capo_account.types.requester_comment.RequesterComment"
        ] = None,
    ) -> "capo_account.types.delete_mpa_configuration_response.DeleteMpaConfigurationResponse":
        """<p>Removes multi-party approval from the calling management account. This operation starts an approval session for the currently associated team and returns an HTTP 202 response. Multi-party approval stays in effect for your account until the team approves the session.</p>

        Args:
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token and the same parameters, the operation returns the result of the original request without an error and doesn't start a new approval session. If you use the same client token with different parameters, the operation returns a <code>ConflictException</code>. Amazon Web Services SDKs generate a client token for you if you don't specify one.</p>
            requester_comment (str, optional): <p>An optional comment, up to 200 characters, that the approvers see with the approval request. Use it to explain why you're removing multi-party approval.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.delete_mpa_configuration_request.DeleteMpaConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.delete_mpa_configuration_response.DeleteMpaConfigurationResponse"
        ]:
            import capo_account._operations.account.delete_mpa_configuration

            (
                output,
                http_response,
            ) = await capo_account._operations.account.delete_mpa_configuration.async_delete_mpa_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.delete_mpa_configuration_request.DeleteMpaConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_account.types.delete_mpa_configuration_request

            return (
                capo_account.types.delete_mpa_configuration_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("DeleteMpaConfiguration", redact_input=_redact_input),
        )
        input_: capo_account.types.delete_mpa_configuration_request.DeleteMpaConfigurationRequest = {}
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if requester_comment is not None:
            input_["requester_comment"] = requester_comment

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_mpa_configuration(
        self, *, config_overrides: Optional[AsyncAccountClientConfig] = None
    ) -> (
        "capo_account.types.get_mpa_configuration_response.GetMpaConfigurationResponse"
    ):
        """<p>Returns the multi-party approval configuration of the calling account, which must be the management account of an organization. A call from any other account returns an <code>AccessDeniedException</code>.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.get_mpa_configuration_request.GetMpaConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.get_mpa_configuration_response.GetMpaConfigurationResponse"
        ]:
            import capo_account._operations.account.get_mpa_configuration

            (
                output,
                http_response,
            ) = await capo_account._operations.account.get_mpa_configuration.async_get_mpa_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetMpaConfiguration")
        )
        input_: capo_account.types.get_mpa_configuration_request.GetMpaConfigurationRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def put_mpa_configuration(
        self,
        *,
        mpa_approval_team_arn: "capo_account.types.mpa_approval_team_arn.MpaApprovalTeamArn",
        protected_actions_version: "capo_account.types.protected_actions_version.ProtectedActionsVersion",
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        client_token: Optional[str] = None,
        requester_comment: Optional[
            "capo_account.types.requester_comment.RequesterComment"
        ] = None,
    ) -> (
        "capo_account.types.put_mpa_configuration_response.PutMpaConfigurationResponse"
    ):
        """<p>Enables multi-party approval for the calling management account, or changes its approval team. The operation starts the required approval sessions and returns an HTTP 202 response. The change takes effect only after every session is approved.</p> <p>To enable multi-party approval, the new team must approve. To change the team, both the new team and the currently associated team must approve.</p> <p>Each approval session lasts 24 hours. If a session is rejected or expires, the configuration doesn't change. The account can have only one pending configuration request at a time.</p> <p>When multi-party approval isn't yet enabled, the request must come from the root user of the management account.</p>

        Args:
            mpa_approval_team_arn (str): <p>The Amazon Resource Name (ARN) of the multi-party approval team to associate with the account. The team must be an <code>AWS::MPA::ApprovalTeam</code> in the calling account, must be active, and must not be pending deletion. It must be different from the team that is currently associated with the account.</p>
            protected_actions_version (str): <p>The version of protected actions to apply to the account. When you enable multi-party approval, including when you re-enable it after removing it, you must specify the newest version (<code>V1</code>). When you change an existing configuration, you can keep the current version or move to a newer version. You can't move to an older version.</p>
            client_token (str, optional): <p>A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. If you retry a request with the same client token and the same parameters, the operation returns the result of the original request without an error and doesn't start new approval sessions. If you use the same client token with different parameters, the operation returns a <code>ConflictException</code>. Amazon Web Services SDKs generate a client token for you if you don't specify one.</p>
            requester_comment (str, optional): <p>An optional comment, up to 200 characters, that the approvers see with the approval request. Use it to explain why you're making the change.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.put_mpa_configuration_request.PutMpaConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.put_mpa_configuration_response.PutMpaConfigurationResponse"
        ]:
            import capo_account._operations.account.put_mpa_configuration

            (
                output,
                http_response,
            ) = await capo_account._operations.account.put_mpa_configuration.async_put_mpa_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.put_mpa_configuration_request.PutMpaConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_account.types.put_mpa_configuration_request

            return capo_account.types.put_mpa_configuration_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("PutMpaConfiguration", redact_input=_redact_input),
        )
        input_: capo_account.types.put_mpa_configuration_request.PutMpaConfigurationRequest = {
            "mpa_approval_team_arn": mpa_approval_team_arn,
            "protected_actions_version": protected_actions_version,
        }
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token
        if requester_comment is not None:
            input_["requester_comment"] = requester_comment

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def send_phone_number_verification(
        self,
        *,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.send_phone_number_verification_response.SendPhoneNumberVerificationResponse":
        """<p>Sends a one-time passcode (OTP) by SMS to the primary contact phone number that is currently associated with the specified Amazon Web Services account, to begin verifying that phone number. You do not supply a phone number in the request; the operation uses the number currently on file for the account. To use this operation, you must have the <code>account:SendPhoneNumberVerification</code> IAM permission. After the code is delivered, call <a>VerifyPhoneNumber</a> with that code to complete verification.</p> <p>For complete details about how to use the primary contact operations, see <a href="https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-contact-primary.html">Update the primary contact for your Amazon Web Services account</a>.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.</p> <p>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.</p> <p>To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated administrator</a> account assigned.</p> <note> <p>The management account can't specify its own <code>AccountId</code>; it must call the operation in standalone context by not including the <code>AccountId</code> parameter.</p> </note> <p>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.send_phone_number_verification_request.SendPhoneNumberVerificationRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.send_phone_number_verification_response.SendPhoneNumberVerificationResponse"
        ]:
            import capo_account._operations.account.send_phone_number_verification

            (
                output,
                http_response,
            ) = await capo_account._operations.account.send_phone_number_verification.async_send_phone_number_verification(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SendPhoneNumberVerification")
        )
        input_: capo_account.types.send_phone_number_verification_request.SendPhoneNumberVerificationRequest = {}
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def verify_phone_number(
        self,
        *,
        otp: "capo_account.types.otp.Otp",
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.verify_phone_number_response.VerifyPhoneNumberResponse":
        """<p>Completes verification of the primary contact phone number for the specified Amazon Web Services account by submitting the one-time passcode (OTP) that was delivered by <a>SendPhoneNumberVerification</a>. You do not supply a phone number in the request; the operation verifies the number that the code was sent to. To use this operation, you must have the <code>account:VerifyPhoneNumber</code> IAM permission.</p> <p>If the primary contact phone number changes after you call <a>SendPhoneNumberVerification</a>, this operation returns a <code>ConflictException</code>. Call <a>SendPhoneNumberVerification</a> again to send a code to the current phone number. If the code is incorrect or has expired, request a new code and try again.</p> <p>For complete details about how to use the primary contact operations, see <a href="https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-contact-primary.html">Update the primary contact for your Amazon Web Services account</a>.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12 digit account ID number of the Amazon Web Services account that you want to access or modify with this operation.</p> <p>If you do not specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation.</p> <p>To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account, and the specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/services-that-can-integrate-account.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated administrator</a> account assigned.</p> <note> <p>The management account can't specify its own <code>AccountId</code>; it must call the operation in standalone context by not including the <code>AccountId</code> parameter.</p> </note> <p>To call this operation on an account that is not a member of an organization, then don't specify this parameter, and call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify.</p>
            otp (str): <p>The one-time passcode (OTP) that was sent by SMS to the account's primary contact phone number by a call to <a>SendPhoneNumberVerification</a>. The code expires 5 minutes after it is sent. If you call <a>SendPhoneNumberVerification</a> again, codes that were sent earlier no longer work.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.verify_phone_number_request.VerifyPhoneNumberRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.verify_phone_number_response.VerifyPhoneNumberResponse"
        ]:
            import capo_account._operations.account.verify_phone_number

            (
                output,
                http_response,
            ) = await capo_account._operations.account.verify_phone_number.async_verify_phone_number(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.verify_phone_number_request.VerifyPhoneNumberRequest",
        ) -> dict[str, Any]:
            import capo_account.types.verify_phone_number_request

            return capo_account.types.verify_phone_number_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("VerifyPhoneNumber", redact_input=_redact_input),
        )
        input_: capo_account.types.verify_phone_number_request.VerifyPhoneNumberRequest = {
            "otp": otp
        }
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def accept_primary_email_update(
        self,
        *,
        primary_email: "capo_account.types.primary_email_address.PrimaryEmailAddress",
        otp: "capo_account.types.otp.Otp",
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
        requester_comment: Optional[
            "capo_account.types.requester_comment.RequesterComment"
        ] = None,
    ) -> "capo_account.types.accept_primary_email_update_response.AcceptPrimaryEmailUpdateResponse":
        """<p>Accepts the request that originated from <a>StartPrimaryEmailUpdate</a> to update the primary email address (also known as the root user email address) for the specified account.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <p>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.</p> <p>The <code>AccountId</code> is optional. If you omit it, the operation applies to the calling account. Omitting <code>AccountId</code> is supported when the caller is the management account of an organization that has multi-party approval enabled.</p> <note> <p>The management account can't specify its own <code>AccountId</code>.</p> </note>
            primary_email (str): <p>The new primary email address for use with the specified account. This must match the <code>PrimaryEmail</code> from the <code>StartPrimaryEmailUpdate</code> API call.</p>
            otp (str): <p>The OTP code sent to the <code>PrimaryEmail</code> specified on the <code>StartPrimaryEmailUpdate</code> API call.</p>
            requester_comment (str, optional): <p>An optional comment, up to 200 characters. When multi-party approval protects the account, accepting the update starts an approval session for the associated team, and the approvers see this comment with the approval request.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.accept_primary_email_update_request.AcceptPrimaryEmailUpdateRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.accept_primary_email_update_response.AcceptPrimaryEmailUpdateResponse"
        ]:
            import capo_account._operations.account.accept_primary_email_update

            (
                output,
                http_response,
            ) = await capo_account._operations.account.accept_primary_email_update.async_accept_primary_email_update(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.accept_primary_email_update_request.AcceptPrimaryEmailUpdateRequest",
        ) -> dict[str, Any]:
            import capo_account.types.accept_primary_email_update_request

            return capo_account.types.accept_primary_email_update_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("AcceptPrimaryEmailUpdate", redact_input=_redact_input),
        )
        input_: capo_account.types.accept_primary_email_update_request.AcceptPrimaryEmailUpdateRequest = {
            "primary_email": primary_email,
            "otp": otp,
        }
        if account_id is not None:
            input_["account_id"] = account_id
        if requester_comment is not None:
            input_["requester_comment"] = requester_comment

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_primary_email(
        self,
        *,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.get_primary_email_response.GetPrimaryEmailResponse":
        """<p>Retrieves the primary email address for the specified account.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <p>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.</p> <p>The <code>AccountId</code> is optional. If you omit it, the operation returns the primary email address of the calling account. Omitting <code>AccountId</code> is supported when the caller is the management account of an organization that has multi-party approval enabled.</p> <note> <p>The management account can't specify its own <code>AccountId</code>.</p> </note>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.get_primary_email_request.GetPrimaryEmailRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.get_primary_email_response.GetPrimaryEmailResponse"
        ]:
            import capo_account._operations.account.get_primary_email

            (
                output,
                http_response,
            ) = await capo_account._operations.account.get_primary_email.async_get_primary_email(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_account.types.get_primary_email_response.GetPrimaryEmailResponse",
        ) -> dict[str, Any]:
            import capo_account.types.get_primary_email_response

            return capo_account.types.get_primary_email_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetPrimaryEmail", redact_output=_redact_output),
        )
        input_: capo_account.types.get_primary_email_request.GetPrimaryEmailRequest = {}
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_primary_email_update_status(
        self,
        *,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.get_primary_email_update_status_response.GetPrimaryEmailUpdateStatusResponse":
        """<p>Retrieves the status of the most recent primary email update for the specified account. For more information about updating the primary email address, see <a href="https://docs.aws.amazon.com/accounts/latest/reference/manage-acct-update-root-user-email.html">Update the primary email address for your AWS account</a>.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <p>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.</p> <p>The <code>AccountId</code> is optional. If you omit it, the operation returns the status of the most recent primary email update request for the calling account.</p> <note> <p>The management account can't specify its own <code>AccountId</code>.</p> </note>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.get_primary_email_update_status_request.GetPrimaryEmailUpdateStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.get_primary_email_update_status_response.GetPrimaryEmailUpdateStatusResponse"
        ]:
            import capo_account._operations.account.get_primary_email_update_status

            (
                output,
                http_response,
            ) = await capo_account._operations.account.get_primary_email_update_status.async_get_primary_email_update_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetPrimaryEmailUpdateStatus")
        )
        input_: capo_account.types.get_primary_email_update_status_request.GetPrimaryEmailUpdateStatusRequest = {}
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def start_primary_email_update(
        self,
        *,
        primary_email: "capo_account.types.primary_email_address.PrimaryEmailAddress",
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.start_primary_email_update_response.StartPrimaryEmailUpdateResponse":
        """<p>Starts the process to update the primary email address for the specified account.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <p>This operation can only be called from the management account or the delegated administrator account of an organization for a member account.</p> <p>The <code>AccountId</code> is optional. If you omit it, the operation applies to the calling account. Omitting <code>AccountId</code> is supported when the caller is the management account of an organization that has multi-party approval enabled.</p> <note> <p>The management account can't specify its own <code>AccountId</code>.</p> </note>
            primary_email (str): <p>The new primary email address (also known as the root user email address) to use in the specified account.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.resource_not_found_exception.ResourceNotFoundException: <p>The operation failed because it specified a resource that can't be found.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.start_primary_email_update_request.StartPrimaryEmailUpdateRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.start_primary_email_update_response.StartPrimaryEmailUpdateResponse"
        ]:
            import capo_account._operations.account.start_primary_email_update

            (
                output,
                http_response,
            ) = await capo_account._operations.account.start_primary_email_update.async_start_primary_email_update(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_account.types.start_primary_email_update_request.StartPrimaryEmailUpdateRequest",
        ) -> dict[str, Any]:
            import capo_account.types.start_primary_email_update_request

            return (
                capo_account.types.start_primary_email_update_request._redact_sensitive(
                    input_
                )
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("StartPrimaryEmailUpdate", redact_input=_redact_input),
        )
        input_: capo_account.types.start_primary_email_update_request.StartPrimaryEmailUpdateRequest = {
            "primary_email": primary_email
        }
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disable_region(
        self,
        *,
        region_name: "capo_account.types.region_name.RegionName",
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> None:
        """<p>Disables (opts-out) a particular Region for an account.</p> <note> <p>The act of disabling a Region will remove all IAM access to any resources that reside in that Region.</p> </note>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. If you don't specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <note> <p>The management account can't specify its own <code>AccountId</code>. It must call the operation in standalone context by not including the <code>AccountId</code> parameter.</p> </note> <p>To call this operation on an account that is not a member of an organization, don't specify this parameter. Instead, call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify.</p>
            region_name (str): <p>Specifies the Region-code for a given Region name (for example, <code>af-south-1</code>). When you disable a Region, Amazon Web Services performs actions to deactivate that Region in your account, such as destroying IAM resources in the Region. This process takes a few minutes for most accounts, but this can take several hours. You cannot enable the Region until the disabling process is fully completed.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.disable_region_request.DisableRegionRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_account._operations.account.disable_region

            (
                output,
                http_response,
            ) = await capo_account._operations.account.disable_region.async_disable_region(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DisableRegion")
        )
        input_: capo_account.types.disable_region_request.DisableRegionRequest = {
            "region_name": region_name
        }
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def enable_region(
        self,
        *,
        region_name: "capo_account.types.region_name.RegionName",
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> None:
        """<p>Enables (opts-in) a particular Region for an account.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. If you don't specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <note> <p>The management account can't specify its own <code>AccountId</code>. It must call the operation in standalone context by not including the <code>AccountId</code> parameter.</p> </note> <p>To call this operation on an account that is not a member of an organization, don't specify this parameter. Instead, call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify.</p>
            region_name (str): <p>Specifies the Region-code for a given Region name (for example, <code>af-south-1</code>). When you enable a Region, Amazon Web Services performs actions to prepare your account in that Region, such as distributing your IAM resources to the Region. This process takes a few minutes for most accounts, but it can take several hours. You cannot use the Region until this process is complete. Furthermore, you cannot disable the Region until the enabling process is fully completed.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.conflict_exception.ConflictException: <p>The request could not be processed because of a conflict in the current status of the resource. This happens in cases such as the following:</p> <ul> <li> <p>You try to enable a Region that is currently being disabled (in a status of DISABLING).</p> </li> <li> <p>You try to change an account’s root user email to an email address that is already in use.</p> </li> <li> <p>The primary contact phone number changes after you call <code>SendPhoneNumberVerification</code> and before you call <code>VerifyPhoneNumber</code>.</p> </li> <li> <p>You call <code>PutMpaConfiguration</code> or <code>DeleteMpaConfiguration</code> while the account has a pending multi-party approval configuration request.</p> </li> </ul>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.enable_region_request.EnableRegionRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_account._operations.account.enable_region

            (
                output,
                http_response,
            ) = await capo_account._operations.account.enable_region.async_enable_region(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("EnableRegion")
        )
        input_: capo_account.types.enable_region_request.EnableRegionRequest = {
            "region_name": region_name
        }
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_region_opt_status(
        self,
        *,
        region_name: "capo_account.types.region_name.RegionName",
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
    ) -> "capo_account.types.get_region_opt_status_response.GetRegionOptStatusResponse":
        """<p>Retrieves the opt-in status of a particular Region.</p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. If you don't specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <note> <p>The management account can't specify its own <code>AccountId</code>. It must call the operation in standalone context by not including the <code>AccountId</code> parameter.</p> </note> <p>To call this operation on an account that is not a member of an organization, don't specify this parameter. Instead, call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify.</p>
            region_name (str): <p>Specifies the Region-code for a given Region name (for example, <code>af-south-1</code>). This function will return the status of whatever Region you pass into this parameter. </p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.get_region_opt_status_request.GetRegionOptStatusRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.get_region_opt_status_response.GetRegionOptStatusResponse"
        ]:
            import capo_account._operations.account.get_region_opt_status

            (
                output,
                http_response,
            ) = await capo_account._operations.account.get_region_opt_status.async_get_region_opt_status(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("GetRegionOptStatus")
        )
        input_: capo_account.types.get_region_opt_status_request.GetRegionOptStatusRequest = {
            "region_name": region_name
        }
        if account_id is not None:
            input_["account_id"] = account_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_regions(
        self,
        *,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
        region_opt_status_contains: Optional[
            "capo_account.types.region_opt_status_list.RegionOptStatusList"
        ] = None,
    ) -> "capo_account.types.list_regions_response.ListRegionsResponse":
        """<p>Lists all the Regions for a given account and their respective opt-in statuses. Optionally, this list can be filtered by the <code>region-opt-status-contains</code> parameter. </p>

        Args:
            account_id (str, optional): <p>Specifies the 12-digit account ID number of the Amazon Web Services account that you want to access or modify with this operation. If you don't specify this parameter, it defaults to the Amazon Web Services account of the identity used to call the operation. To use this parameter, the caller must be an identity in the <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#account">organization's management account</a> or a delegated administrator account. The specified account ID must be a member account in the same organization. The organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_manage_org_support-all-features.html">all features enabled</a>, and the organization must have <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_integrate_services.html">trusted access</a> enabled for the Account Management service, and optionally a <a href="https://docs.aws.amazon.com/organizations/latest/userguide/orgs_getting-started_concepts.html#delegated-admin">delegated admin</a> account assigned.</p> <note> <p>The management account can't specify its own <code>AccountId</code>. It must call the operation in standalone context by not including the <code>AccountId</code> parameter.</p> </note> <p>To call this operation on an account that is not a member of an organization, don't specify this parameter. Instead, call the operation using an identity belonging to the account whose contacts you wish to retrieve or modify.</p>
            max_results (int, optional): <p>The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a <code>NextToken</code> is provided in the command’s output. To resume pagination, provide the <code>NextToken</code> value in the <code>starting-token</code> argument of a subsequent command. Do not use the <code>NextToken</code> response element directly outside of the Amazon Web Services CLI. For usage examples, see <a href="http://docs.aws.amazon.com/cli/latest/userguide/pagination.html">Pagination</a> in the <i>Amazon Web Services Command Line Interface User Guide</i>. </p>
            next_token (str, optional): <p>A token used to specify where to start paginating. This is the <code>NextToken</code> from a previously truncated response. For usage examples, see <a href="http://docs.aws.amazon.com/cli/latest/userguide/pagination.html">Pagination</a> in the <i>Amazon Web Services Command Line Interface User Guide</i>.</p>
            region_opt_status_contains (list[str], optional): <p>A list of Region statuses (Enabling, Enabled, Disabling, Disabled, Enabled_by_default) to use to filter the list of Regions for a given account. For example, passing in a value of ENABLING will only return a list of Regions with a Region status of ENABLING.</p>

        Raises:
            capo_account.errors.access_denied_exception.AccessDeniedException: <p>The operation failed because the calling identity doesn't have the minimum required permissions.</p>
            capo_account.errors.internal_server_exception.InternalServerException: <p>The operation failed because of an error internal to Amazon Web Services. Try your operation again later.</p>
            capo_account.errors.too_many_requests_exception.TooManyRequestsException: <p>The operation failed because it was called too frequently and exceeded a throttle limit.</p>
            capo_account.errors.validation_exception.ValidationException: <p>The operation failed because one of the input parameters was invalid.</p>
            capo_account.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_account.types.list_regions_request.ListRegionsRequest]",
        ) -> AsyncOperationResponse[
            "capo_account.types.list_regions_response.ListRegionsResponse"
        ]:
            import capo_account._operations.account.list_regions

            (
                output,
                http_response,
            ) = await capo_account._operations.account.list_regions.async_list_regions(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListRegions")
        )
        input_: capo_account.types.list_regions_request.ListRegionsRequest = {}
        if account_id is not None:
            input_["account_id"] = account_id
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if region_opt_status_contains is not None:
            input_["region_opt_status_contains"] = region_opt_status_contains

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_regions(
        self,
        *,
        config_overrides: Optional[AsyncAccountClientConfig] = None,
        account_id: Optional["capo_account.types.account_id.AccountId"] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
        region_opt_status_contains: Optional[
            "capo_account.types.region_opt_status_list.RegionOptStatusList"
        ] = None,
    ) -> "AsyncIterator[capo_account.types.region.Region]":
        _token = next_token
        while True:
            _response = await self.list_regions(
                config_overrides=config_overrides,
                account_id=account_id,
                max_results=max_results,
                next_token=_token,
                region_opt_status_contains=region_opt_status_contains,
            )
            _page = _resolve_path(_response, ("regions",))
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

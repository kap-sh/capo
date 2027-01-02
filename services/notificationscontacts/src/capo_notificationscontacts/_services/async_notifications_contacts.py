"""Generated from Smithy shape ``com.amazonaws.notificationscontacts#NotificationsContacts``."""

import warnings
from collections.abc import AsyncIterator
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_notificationscontacts._auth._signers
import capo_notificationscontacts._auth._sigv4
from capo_notificationscontacts._auth._identity import Credentials
from capo_notificationscontacts._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_notificationscontacts._auth._zapros_handler import AuthMiddleware
from capo_notificationscontacts._pagination import resolve_path as _resolve_path
from capo_notificationscontacts._resources.notifications_contacts.email_contact_resource import (
    AsyncEmailContactResource,
)
from capo_notificationscontacts._services._aws_config import aaws_config
from capo_notificationscontacts._services._pipeline import (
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
    import capo_notificationscontacts.types.activate_email_contact_request
    import capo_notificationscontacts.types.activate_email_contact_response
    import capo_notificationscontacts.types.create_email_contact_request
    import capo_notificationscontacts.types.create_email_contact_response
    import capo_notificationscontacts.types.delete_email_contact_request
    import capo_notificationscontacts.types.delete_email_contact_response
    import capo_notificationscontacts.types.email_contact
    import capo_notificationscontacts.types.email_contact_address
    import capo_notificationscontacts.types.email_contact_arn
    import capo_notificationscontacts.types.email_contact_name
    import capo_notificationscontacts.types.get_email_contact_request
    import capo_notificationscontacts.types.get_email_contact_response
    import capo_notificationscontacts.types.list_email_contacts_request
    import capo_notificationscontacts.types.list_email_contacts_response
    import capo_notificationscontacts.types.list_tags_for_resource_request
    import capo_notificationscontacts.types.list_tags_for_resource_response
    import capo_notificationscontacts.types.send_activation_code_request
    import capo_notificationscontacts.types.send_activation_code_response
    import capo_notificationscontacts.types.tag_keys
    import capo_notificationscontacts.types.tag_map
    import capo_notificationscontacts.types.tag_resource_request
    import capo_notificationscontacts.types.tag_resource_response
    import capo_notificationscontacts.types.token
    import capo_notificationscontacts.types.untag_resource_request
    import capo_notificationscontacts.types.untag_resource_response


class AsyncNotificationsContactsClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    use_fips: bool | None
    endpoint: str | None
    region: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncNotificationsContactsClient:
    """A client for the ``NotificationsContacts`` service.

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
        self._config = AsyncNotificationsContactsClientConfig(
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
        self.email_contact_resource = AsyncEmailContactResource(self)

    def _operation_options(
        self,
        config_overrides: Optional[AsyncNotificationsContactsClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncNotificationsContactsClientConfig = config_overrides or {}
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

    async def list_tags_for_resource(
        self,
        *,
        arn: "capo_notificationscontacts.types.email_contact_arn.EmailContactArn",
        config_overrides: Optional[AsyncNotificationsContactsClientConfig] = None,
    ) -> "capo_notificationscontacts.types.list_tags_for_resource_response.ListTagsForResourceResponse":
        """<p>Lists all of the tags associated with the Amazon Resource Name (ARN) that you specify. The resource can be a user, server, or role.</p>

        Args:
            arn (str): <p>The ARN you specified to list the tags of.</p>

        Raises:
            capo_notificationscontacts.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_notificationscontacts.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_notificationscontacts.errors.resource_not_found_exception.ResourceNotFoundException: <p>Your request references a resource which does not exist. </p>
            capo_notificationscontacts.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_notificationscontacts.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_notificationscontacts.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_notificationscontacts.types.list_tags_for_resource_request.ListTagsForResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_notificationscontacts.types.list_tags_for_resource_response.ListTagsForResourceResponse"
        ]:
            import capo_notificationscontacts._operations.notifications_contacts.list_tags_for_resource

            (
                output,
                http_response,
            ) = await capo_notificationscontacts._operations.notifications_contacts.list_tags_for_resource.async_list_tags_for_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("ListTagsForResource")
        )
        input_: capo_notificationscontacts.types.list_tags_for_resource_request.ListTagsForResourceRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def tag_resource(
        self,
        *,
        arn: "capo_notificationscontacts.types.email_contact_arn.EmailContactArn",
        tags: "capo_notificationscontacts.types.tag_map.TagMap",
        config_overrides: Optional[AsyncNotificationsContactsClientConfig] = None,
    ) -> "capo_notificationscontacts.types.tag_resource_response.TagResourceResponse":
        """<p>Attaches a key-value pair to a resource, as identified by its Amazon Resource Name (ARN). Taggable resources in AWS User Notifications Contacts include email contacts.</p>

        Args:
            arn (str): <p>The ARN of the configuration.</p>
            tags (dict[str, str]): <p>A list of tags to apply to the configuration.</p>

        Raises:
            capo_notificationscontacts.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_notificationscontacts.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_notificationscontacts.errors.resource_not_found_exception.ResourceNotFoundException: <p>Your request references a resource which does not exist. </p>
            capo_notificationscontacts.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_notificationscontacts.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_notificationscontacts.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_notificationscontacts.types.tag_resource_request.TagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_notificationscontacts.types.tag_resource_response.TagResourceResponse"
        ]:
            import capo_notificationscontacts._operations.notifications_contacts.tag_resource

            (
                output,
                http_response,
            ) = await capo_notificationscontacts._operations.notifications_contacts.tag_resource.async_tag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("TagResource")
        )
        input_: capo_notificationscontacts.types.tag_resource_request.TagResourceRequest = {
            "arn": arn,
            "tags": tags,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def untag_resource(
        self,
        *,
        arn: "capo_notificationscontacts.types.email_contact_arn.EmailContactArn",
        tag_keys: "capo_notificationscontacts.types.tag_keys.TagKeys",
        config_overrides: Optional[AsyncNotificationsContactsClientConfig] = None,
    ) -> (
        "capo_notificationscontacts.types.untag_resource_response.UntagResourceResponse"
    ):
        """<p>Detaches a key-value pair from a resource, as identified by its Amazon Resource Name (ARN). Taggable resources in AWS User Notifications Contacts include email contacts..</p>

        Args:
            arn (str): <p>The value of the resource that will have the tag removed. An Amazon Resource Name (ARN) is an identifier for a specific AWS resource, such as a server, user, or role.</p>
            tag_keys (list[str]): <p>Specifies a list of tag keys that you want to remove from the specified resources.</p>

        Raises:
            capo_notificationscontacts.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_notificationscontacts.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_notificationscontacts.errors.resource_not_found_exception.ResourceNotFoundException: <p>Your request references a resource which does not exist. </p>
            capo_notificationscontacts.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_notificationscontacts.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_notificationscontacts.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_notificationscontacts.types.untag_resource_request.UntagResourceRequest]",
        ) -> AsyncOperationResponse[
            "capo_notificationscontacts.types.untag_resource_response.UntagResourceResponse"
        ]:
            import capo_notificationscontacts._operations.notifications_contacts.untag_resource

            (
                output,
                http_response,
            ) = await capo_notificationscontacts._operations.notifications_contacts.untag_resource.async_untag_resource(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("UntagResource")
        )
        input_: capo_notificationscontacts.types.untag_resource_request.UntagResourceRequest = {
            "arn": arn,
            "tag_keys": tag_keys,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def create_email_contact(
        self,
        *,
        name: "capo_notificationscontacts.types.email_contact_name.EmailContactName",
        email_address: "capo_notificationscontacts.types.email_contact_address.EmailContactAddress",
        config_overrides: Optional[AsyncNotificationsContactsClientConfig] = None,
        tags: Optional["capo_notificationscontacts.types.tag_map.TagMap"] = None,
    ) -> "capo_notificationscontacts.types.create_email_contact_response.CreateEmailContactResponse":
        """<p>Creates an email contact for the provided email address.</p>

        Args:
            name (str): <p>The name of the email contact.</p>
            email_address (str): <p>The email address this email contact points to. The activation email and any subscribed emails are sent here.</p> <note> <p>This email address can't receive emails until it's activated.</p> </note>
            tags (dict[str, str], optional): <p>A map of tags assigned to a resource. A tag is a string-to-string map of key-value pairs.</p>

        Raises:
            capo_notificationscontacts.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_notificationscontacts.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_notificationscontacts.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_notificationscontacts.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: <p> Request would cause a service quota to be exceeded.</p>
            capo_notificationscontacts.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_notificationscontacts.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_notificationscontacts.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_notificationscontacts.types.create_email_contact_request.CreateEmailContactRequest]",
        ) -> AsyncOperationResponse[
            "capo_notificationscontacts.types.create_email_contact_response.CreateEmailContactResponse"
        ]:
            import capo_notificationscontacts._operations.notifications_contacts.create_email_contact

            (
                output,
                http_response,
            ) = await capo_notificationscontacts._operations.notifications_contacts.create_email_contact.async_create_email_contact(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_notificationscontacts.types.create_email_contact_request.CreateEmailContactRequest",
        ) -> dict[str, Any]:
            import capo_notificationscontacts.types.create_email_contact_request

            return capo_notificationscontacts.types.create_email_contact_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("CreateEmailContact", redact_input=_redact_input),
        )
        input_: capo_notificationscontacts.types.create_email_contact_request.CreateEmailContactRequest = {
            "name": name,
            "email_address": email_address,
        }
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_email_contact(
        self,
        *,
        arn: "capo_notificationscontacts.types.email_contact_arn.EmailContactArn",
        config_overrides: Optional[AsyncNotificationsContactsClientConfig] = None,
    ) -> "capo_notificationscontacts.types.get_email_contact_response.GetEmailContactResponse":
        """<p>Returns an email contact.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the email contact to get.</p>

        Raises:
            capo_notificationscontacts.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_notificationscontacts.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_notificationscontacts.errors.resource_not_found_exception.ResourceNotFoundException: <p>Your request references a resource which does not exist. </p>
            capo_notificationscontacts.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_notificationscontacts.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_notificationscontacts.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_notificationscontacts.types.get_email_contact_request.GetEmailContactRequest]",
        ) -> AsyncOperationResponse[
            "capo_notificationscontacts.types.get_email_contact_response.GetEmailContactResponse"
        ]:
            import capo_notificationscontacts._operations.notifications_contacts.get_email_contact

            (
                output,
                http_response,
            ) = await capo_notificationscontacts._operations.notifications_contacts.get_email_contact.async_get_email_contact(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_notificationscontacts.types.get_email_contact_response.GetEmailContactResponse",
        ) -> dict[str, Any]:
            import capo_notificationscontacts.types.get_email_contact_response

            return capo_notificationscontacts.types.get_email_contact_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("GetEmailContact", redact_output=_redact_output),
        )
        input_: capo_notificationscontacts.types.get_email_contact_request.GetEmailContactRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete_email_contact(
        self,
        *,
        arn: "capo_notificationscontacts.types.email_contact_arn.EmailContactArn",
        config_overrides: Optional[AsyncNotificationsContactsClientConfig] = None,
    ) -> "capo_notificationscontacts.types.delete_email_contact_response.DeleteEmailContactResponse":
        """<p>Deletes an email contact.</p> <note> <p>Deleting an email contact removes it from all associated notification configurations.</p> </note>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>

        Raises:
            capo_notificationscontacts.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_notificationscontacts.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_notificationscontacts.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_notificationscontacts.errors.resource_not_found_exception.ResourceNotFoundException: <p>Your request references a resource which does not exist. </p>
            capo_notificationscontacts.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_notificationscontacts.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_notificationscontacts.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_notificationscontacts.types.delete_email_contact_request.DeleteEmailContactRequest]",
        ) -> AsyncOperationResponse[
            "capo_notificationscontacts.types.delete_email_contact_response.DeleteEmailContactResponse"
        ]:
            import capo_notificationscontacts._operations.notifications_contacts.delete_email_contact

            (
                output,
                http_response,
            ) = await capo_notificationscontacts._operations.notifications_contacts.delete_email_contact.async_delete_email_contact(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("DeleteEmailContact")
        )
        input_: capo_notificationscontacts.types.delete_email_contact_request.DeleteEmailContactRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_email_contacts(
        self,
        *,
        config_overrides: Optional[AsyncNotificationsContactsClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "capo_notificationscontacts.types.list_email_contacts_response.ListEmailContactsResponse":
        """<p>Lists all email contacts created under the Account.</p>

        Args:
            max_results (int, optional): <p>The maximum number of results to include in the response. If more results exist than the specified MaxResults value, a token is included in the response so that the remaining results can be retrieved.</p>
            next_token (str, optional): <p>An optional token returned from a prior request. Use this token for pagination of results from this action. If this parameter is specified, the response includes only results beyond the token, up to the value specified by MaxResults.</p>

        Raises:
            capo_notificationscontacts.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_notificationscontacts.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_notificationscontacts.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_notificationscontacts.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_notificationscontacts.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_notificationscontacts.types.list_email_contacts_request.ListEmailContactsRequest]",
        ) -> AsyncOperationResponse[
            "capo_notificationscontacts.types.list_email_contacts_response.ListEmailContactsResponse"
        ]:
            import capo_notificationscontacts._operations.notifications_contacts.list_email_contacts

            (
                output,
                http_response,
            ) = await capo_notificationscontacts._operations.notifications_contacts.list_email_contacts.async_list_email_contacts(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_notificationscontacts.types.list_email_contacts_response.ListEmailContactsResponse",
        ) -> dict[str, Any]:
            import capo_notificationscontacts.types.list_email_contacts_response

            return capo_notificationscontacts.types.list_email_contacts_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ListEmailContacts", redact_output=_redact_output),
        )
        input_: capo_notificationscontacts.types.list_email_contacts_request.ListEmailContactsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def iter_list_email_contacts(
        self,
        *,
        config_overrides: Optional[AsyncNotificationsContactsClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional[str] = None,
    ) -> "AsyncIterator[capo_notificationscontacts.types.email_contact.EmailContact]":
        _token = next_token
        while True:
            _response = await self.list_email_contacts(
                config_overrides=config_overrides,
                max_results=max_results,
                next_token=_token,
            )
            _page = _resolve_path(_response, ("email_contacts",))
            for _item in _page or []:
                yield _item
            _next_token = _resolve_path(_response, ("next_token",))
            if not _next_token or _next_token == _token:
                break
            _token = _next_token

    async def activate_email_contact(
        self,
        *,
        arn: "capo_notificationscontacts.types.email_contact_arn.EmailContactArn",
        code: "capo_notificationscontacts.types.token.Token",
        config_overrides: Optional[AsyncNotificationsContactsClientConfig] = None,
    ) -> "capo_notificationscontacts.types.activate_email_contact_response.ActivateEmailContactResponse":
        """<p>Activates an email contact using an activation code. This code is in the activation email sent to the email address associated with this email contact.</p>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>
            code (str): <p>The activation code for this email contact.</p> <p>An email contact has a maximum of five activation attempts. Activation codes expire after 12 hours and are generated by the <a href="https://docs.aws.amazon.com/notificationscontacts/latest/APIReference/API_SendActivationCode.html">SendActivationCode</a> API action.</p>

        Raises:
            capo_notificationscontacts.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_notificationscontacts.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_notificationscontacts.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_notificationscontacts.errors.resource_not_found_exception.ResourceNotFoundException: <p>Your request references a resource which does not exist. </p>
            capo_notificationscontacts.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_notificationscontacts.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_notificationscontacts.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_notificationscontacts.types.activate_email_contact_request.ActivateEmailContactRequest]",
        ) -> AsyncOperationResponse[
            "capo_notificationscontacts.types.activate_email_contact_response.ActivateEmailContactResponse"
        ]:
            import capo_notificationscontacts._operations.notifications_contacts.activate_email_contact

            (
                output,
                http_response,
            ) = await capo_notificationscontacts._operations.notifications_contacts.activate_email_contact.async_activate_email_contact(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_notificationscontacts.types.activate_email_contact_request.ActivateEmailContactRequest",
        ) -> dict[str, Any]:
            import capo_notificationscontacts.types.activate_email_contact_request

            return capo_notificationscontacts.types.activate_email_contact_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._operation_options(
            config_overrides,
            OperationLogging("ActivateEmailContact", redact_input=_redact_input),
        )
        input_: capo_notificationscontacts.types.activate_email_contact_request.ActivateEmailContactRequest = {
            "arn": arn,
            "code": code,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def send_activation_code(
        self,
        *,
        arn: "capo_notificationscontacts.types.email_contact_arn.EmailContactArn",
        config_overrides: Optional[AsyncNotificationsContactsClientConfig] = None,
    ) -> "capo_notificationscontacts.types.send_activation_code_response.SendActivationCodeResponse":
        """<p>Sends an activation email to the email address associated with the specified email contact.</p> <note> <p>It might take a few minutes for the activation email to arrive. If it doesn't arrive, check in your spam folder or try sending another activation email.</p> </note>

        Args:
            arn (str): <p>The Amazon Resource Name (ARN) of the resource.</p>

        Raises:
            capo_notificationscontacts.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_notificationscontacts.errors.conflict_exception.ConflictException: <p>Updating or deleting a resource can cause an inconsistent state.</p>
            capo_notificationscontacts.errors.internal_server_exception.InternalServerException: <p>Unexpected error during processing of request.</p>
            capo_notificationscontacts.errors.resource_not_found_exception.ResourceNotFoundException: <p>Your request references a resource which does not exist. </p>
            capo_notificationscontacts.errors.throttling_exception.ThrottlingException: <p>The request was denied due to request throttling.</p>
            capo_notificationscontacts.errors.validation_exception.ValidationException: <p>The input fails to satisfy the constraints specified by an AWS service.</p>
            capo_notificationscontacts.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_notificationscontacts.types.send_activation_code_request.SendActivationCodeRequest]",
        ) -> AsyncOperationResponse[
            "capo_notificationscontacts.types.send_activation_code_response.SendActivationCodeResponse"
        ]:
            import capo_notificationscontacts._operations.notifications_contacts.send_activation_code

            (
                output,
                http_response,
            ) = await capo_notificationscontacts._operations.notifications_contacts.send_activation_code.async_send_activation_code(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._operation_options(
            config_overrides, OperationLogging("SendActivationCode")
        )
        input_: capo_notificationscontacts.types.send_activation_code_request.SendActivationCodeRequest = {
            "arn": arn
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()

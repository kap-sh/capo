"""Generated from Smithy shape ``com.amazonaws.lexruntimev2#AWSDeepSenseRunTimeServiceApi2_0``."""

import warnings
from collections.abc import AsyncGenerator, AsyncIterator
from contextlib import asynccontextmanager
from typing import TYPE_CHECKING, Any, Iterable, Literal, Optional

from typing_extensions import Self, TypedDict
from zapros import AsyncBaseHandler, AsyncClient

import capo_lex_runtime_v2._auth._signers
import capo_lex_runtime_v2._auth._sigv4
from capo_lex_runtime_v2._auth._identity import Credentials
from capo_lex_runtime_v2._auth._providers import (
    CredentialsProvider,
    IdentityProvider,
    StaticAwsCredentialsProvider,
    default_aws_credentials_chain,
)
from capo_lex_runtime_v2._auth._zapros_handler import AuthMiddleware
from capo_lex_runtime_v2._body import Body
from capo_lex_runtime_v2._iter import ensure_async_iterator
from capo_lex_runtime_v2._services._aws_config import aaws_config
from capo_lex_runtime_v2._services._pipeline import (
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
    awatch_event_stream,
)

if TYPE_CHECKING:
    import capo_lex_runtime_v2.types.blob_stream
    import capo_lex_runtime_v2.types.bot_alias_identifier
    import capo_lex_runtime_v2.types.bot_identifier
    import capo_lex_runtime_v2.types.conversation_mode
    import capo_lex_runtime_v2.types.delete_session_request
    import capo_lex_runtime_v2.types.delete_session_response
    import capo_lex_runtime_v2.types.get_session_request
    import capo_lex_runtime_v2.types.get_session_response
    import capo_lex_runtime_v2.types.locale_id
    import capo_lex_runtime_v2.types.messages
    import capo_lex_runtime_v2.types.non_empty_string
    import capo_lex_runtime_v2.types.put_session_request
    import capo_lex_runtime_v2.types.put_session_response
    import capo_lex_runtime_v2.types.recognize_text_request
    import capo_lex_runtime_v2.types.recognize_text_response
    import capo_lex_runtime_v2.types.recognize_utterance_request
    import capo_lex_runtime_v2.types.recognize_utterance_response
    import capo_lex_runtime_v2.types.sensitive_non_empty_string
    import capo_lex_runtime_v2.types.session_id
    import capo_lex_runtime_v2.types.session_state
    import capo_lex_runtime_v2.types.start_conversation_request
    import capo_lex_runtime_v2.types.start_conversation_request_event_stream
    import capo_lex_runtime_v2.types.start_conversation_response
    import capo_lex_runtime_v2.types.string_map
    import capo_lex_runtime_v2.types.text


class AsyncLexRuntimeV2ClientConfig(TypedDict, total=False, closed=True):
    operation_interceptors: Iterable[AsyncInterceptor[Any, Any]]
    retry_max_attempts: int | None
    retry_mode: Literal["standard", "adaptive"] | None
    region: str | None
    use_dual_stack: bool | None
    use_fips: bool | None
    endpoint: str | None
    credentials_provider: IdentityProvider[Credentials] | None
    anonymous: bool | None


class AsyncLexRuntimeV2Client:
    """A client for the ``LexRuntimeV2`` service.

    Args:
        http_handler: HTTP handler for sending requests. If not provided, creates a default handler.
        operation_interceptors: Interceptors that wrap every operation call. If not provided, defaults to an empty list.
        retry_max_attempts: Maximum number of times to retry a failed operation. Defaults to 3.
        retry_mode: ``"standard"`` (the default) or ``"adaptive"``, which also slows the whole client down when the service throttles it.
        region: The value of the ``AWS::Region`` endpoint parameter.
        use_dual_stack: The value of the ``AWS::UseDualStack`` endpoint parameter.
        use_fips: The value of the ``AWS::UseFIPS`` endpoint parameter.
        endpoint: The value of the ``SDK::Endpoint`` endpoint parameter.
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
        region: str | None = None,
        use_dual_stack: bool | None = None,
        use_fips: bool | None = None,
        endpoint: str | None = None,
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
        self._config = AsyncLexRuntimeV2ClientConfig(
            {
                "operation_interceptors": operation_interceptors or [],
                "retry_max_attempts": retry_max_attempts,
                "retry_mode": retry_mode,
                "region": region,
                "use_dual_stack": use_dual_stack,
                "use_fips": use_fips,
                "endpoint": endpoint,
                "credentials_provider": resolved_credentials_provider,
                "anonymous": anonymous,
            }
        )

    def operation_options(
        self,
        config_overrides: Optional[AsyncLexRuntimeV2ClientConfig] = None,
        operation_logging: OperationLogging | None = None,
    ) -> tuple[Iterable[AsyncInterceptor[Any, Any]], AsyncOperationOptions]:
        overrides: AsyncLexRuntimeV2ClientConfig = config_overrides or {}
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
            region=overrides.get("region", self._config.get("region")),
            use_dual_stack=overrides.get(
                "use_dual_stack", self._config.get("use_dual_stack")
            ),
            use_fips=overrides.get("use_fips", self._config.get("use_fips")),
            endpoint=overrides.get("endpoint", self._config.get("endpoint")),
            credentials_provider=overrides.get(
                "credentials_provider", self._config.get("credentials_provider")
            ),
            anonymous=overrides.get("anonymous", self._config.get("anonymous")),
        )
        return interceptors_, options_

    async def delete_session(
        self,
        bot_id: "capo_lex_runtime_v2.types.bot_identifier.BotIdentifier",
        bot_alias_id: "capo_lex_runtime_v2.types.bot_alias_identifier.BotAliasIdentifier",
        locale_id: "capo_lex_runtime_v2.types.locale_id.LocaleId",
        session_id: "capo_lex_runtime_v2.types.session_id.SessionId",
        *,
        config_overrides: Optional[AsyncLexRuntimeV2ClientConfig] = None,
    ) -> "capo_lex_runtime_v2.types.delete_session_response.DeleteSessionResponse":
        """<p>Removes session information for a specified bot, alias, and user ID. </p> <p>You can use this operation to restart a conversation with a bot. When you remove a session, the entire history of the session is removed so that you can start again.</p> <p>You don't need to delete a session. Sessions have a time limit and will expire. Set the session time limit when you create the bot. The default is 5 minutes, but you can specify anything between 1 minute and 24 hours.</p> <p>If you specify a bot or alias ID that doesn't exist, you receive a <code>BadRequestException.</code> </p> <p>If the locale doesn't exist in the bot, or if the locale hasn't been enables for the alias, you receive a <code>BadRequestException</code>.</p>

        Args:
            bot_id (str): <p>The identifier of the bot that contains the session data.</p>
            bot_alias_id (str): <p>The alias identifier in use for the bot that contains the session data.</p>
            locale_id (str): <p>The locale where the session is in use.</p>
            session_id (str): <p>The identifier of the session to delete.</p>

        Raises:
            capo_lex_runtime_v2.errors.access_denied_exception.AccessDeniedException: <p></p>
            capo_lex_runtime_v2.errors.conflict_exception.ConflictException: <p></p>
            capo_lex_runtime_v2.errors.internal_server_exception.InternalServerException: <p></p>
            capo_lex_runtime_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p></p>
            capo_lex_runtime_v2.errors.throttling_exception.ThrottlingException: <p></p>
            capo_lex_runtime_v2.errors.validation_exception.ValidationException: <p></p>
            capo_lex_runtime_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lex_runtime_v2.types.delete_session_request.DeleteSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_lex_runtime_v2.types.delete_session_response.DeleteSessionResponse"
        ]:
            import capo_lex_runtime_v2._operations.aws_deep_sense_run_time_service_api2_0.delete_session

            (
                output,
                http_response,
            ) = await capo_lex_runtime_v2._operations.aws_deep_sense_run_time_service_api2_0.delete_session.async_delete_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self.operation_options(
            config_overrides, OperationLogging("DeleteSession")
        )
        input_: capo_lex_runtime_v2.types.delete_session_request.DeleteSessionRequest = {
            "bot_id": bot_id,
            "bot_alias_id": bot_alias_id,
            "locale_id": locale_id,
            "session_id": session_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_session(
        self,
        bot_id: "capo_lex_runtime_v2.types.bot_identifier.BotIdentifier",
        bot_alias_id: "capo_lex_runtime_v2.types.bot_alias_identifier.BotAliasIdentifier",
        locale_id: "capo_lex_runtime_v2.types.locale_id.LocaleId",
        session_id: "capo_lex_runtime_v2.types.session_id.SessionId",
        *,
        config_overrides: Optional[AsyncLexRuntimeV2ClientConfig] = None,
    ) -> "capo_lex_runtime_v2.types.get_session_response.GetSessionResponse":
        """<p>Returns session information for a specified bot, alias, and user.</p> <p>For example, you can use this operation to retrieve session information for a user that has left a long-running session in use.</p> <p>If the bot, alias, or session identifier doesn't exist, Amazon Lex V2 returns a <code>BadRequestException</code>. If the locale doesn't exist or is not enabled for the alias, you receive a <code>BadRequestException</code>.</p>

        Args:
            bot_id (str): <p>The identifier of the bot that contains the session data.</p>
            bot_alias_id (str): <p>The alias identifier in use for the bot that contains the session data.</p>
            locale_id (str): <p>The locale where the session is in use.</p>
            session_id (str): <p>The identifier of the session to return.</p>

        Raises:
            capo_lex_runtime_v2.errors.access_denied_exception.AccessDeniedException: <p></p>
            capo_lex_runtime_v2.errors.internal_server_exception.InternalServerException: <p></p>
            capo_lex_runtime_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p></p>
            capo_lex_runtime_v2.errors.throttling_exception.ThrottlingException: <p></p>
            capo_lex_runtime_v2.errors.validation_exception.ValidationException: <p></p>
            capo_lex_runtime_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lex_runtime_v2.types.get_session_request.GetSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_lex_runtime_v2.types.get_session_response.GetSessionResponse"
        ]:
            import capo_lex_runtime_v2._operations.aws_deep_sense_run_time_service_api2_0.get_session

            (
                output,
                http_response,
            ) = await capo_lex_runtime_v2._operations.aws_deep_sense_run_time_service_api2_0.get_session.async_get_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_lex_runtime_v2.types.get_session_response.GetSessionResponse",
        ) -> dict[str, Any]:
            import capo_lex_runtime_v2.types.get_session_response

            return capo_lex_runtime_v2.types.get_session_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging("GetSession", redact_output=_redact_output),
        )
        input_: capo_lex_runtime_v2.types.get_session_request.GetSessionRequest = {
            "bot_id": bot_id,
            "bot_alias_id": bot_alias_id,
            "locale_id": locale_id,
            "session_id": session_id,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    @asynccontextmanager
    async def put_session(
        self,
        bot_id: "capo_lex_runtime_v2.types.bot_identifier.BotIdentifier",
        bot_alias_id: "capo_lex_runtime_v2.types.bot_alias_identifier.BotAliasIdentifier",
        locale_id: "capo_lex_runtime_v2.types.locale_id.LocaleId",
        session_id: "capo_lex_runtime_v2.types.session_id.SessionId",
        session_state: "capo_lex_runtime_v2.types.session_state.SessionState",
        *,
        config_overrides: Optional[AsyncLexRuntimeV2ClientConfig] = None,
        messages: Optional["capo_lex_runtime_v2.types.messages.Messages"] = None,
        request_attributes: Optional[
            "capo_lex_runtime_v2.types.string_map.StringMap"
        ] = None,
        response_content_type: Optional[
            "capo_lex_runtime_v2.types.non_empty_string.NonEmptyString"
        ] = None,
    ) -> "AsyncGenerator[capo_lex_runtime_v2.types.put_session_response.PutSessionResponse]":
        """<p>Creates a new session or modifies an existing session with an Amazon Lex V2 bot. Use this operation to enable your application to set the state of the bot.</p>

        Args:
            bot_id (str): <p>The identifier of the bot that receives the session data.</p>
            bot_alias_id (str): <p>The alias identifier of the bot that receives the session data.</p>
            locale_id (str): <p>The locale where the session is in use.</p>
            session_id (str): <p>The identifier of the session that receives the session data.</p>
            messages (list[capo_lex_runtime_v2.types.message.Message], optional): <p>A list of messages to send to the user. Messages are sent in the order that they are defined in the list.</p>
            session_state (capo_lex_runtime_v2.types.session_state.SessionState): <p>Sets the state of the session with the user. You can use this to set the current intent, attributes, context, and dialog action. Use the dialog action to determine the next step that Amazon Lex V2 should use in the conversation with the user.</p>
            request_attributes (dict[str, str], optional): <p>Request-specific information passed between Amazon Lex V2 and the client application.</p> <p>The namespace <code>x-amz-lex:</code> is reserved for special attributes. Don't create any request attributes with the prefix <code>x-amz-lex:</code>.</p>
            response_content_type (str, optional): <p>The message that Amazon Lex V2 returns in the response can be either text or speech depending on the value of this parameter. </p> <ul> <li> <p>If the value is <code>text/plain; charset=utf-8</code>, Amazon Lex V2 returns text in the response.</p> </li> </ul>

        Raises:
            capo_lex_runtime_v2.errors.access_denied_exception.AccessDeniedException: <p></p>
            capo_lex_runtime_v2.errors.bad_gateway_exception.BadGatewayException: <p></p>
            capo_lex_runtime_v2.errors.conflict_exception.ConflictException: <p></p>
            capo_lex_runtime_v2.errors.dependency_failed_exception.DependencyFailedException: <p></p>
            capo_lex_runtime_v2.errors.internal_server_exception.InternalServerException: <p></p>
            capo_lex_runtime_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p></p>
            capo_lex_runtime_v2.errors.throttling_exception.ThrottlingException: <p></p>
            capo_lex_runtime_v2.errors.validation_exception.ValidationException: <p></p>
            capo_lex_runtime_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lex_runtime_v2.types.put_session_request.PutSessionRequest]",
        ) -> AsyncOperationResponse[
            "capo_lex_runtime_v2.types.put_session_response.PutSessionResponse"
        ]:
            import capo_lex_runtime_v2._operations.aws_deep_sense_run_time_service_api2_0.put_session

            (
                output,
                http_response,
            ) = await capo_lex_runtime_v2._operations.aws_deep_sense_run_time_service_api2_0.put_session.async_put_session(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_lex_runtime_v2.types.put_session_request.PutSessionRequest",
        ) -> dict[str, Any]:
            import capo_lex_runtime_v2.types.put_session_request

            return capo_lex_runtime_v2.types.put_session_request.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_lex_runtime_v2.types.put_session_response.PutSessionResponse",
        ) -> dict[str, Any]:
            import capo_lex_runtime_v2.types.put_session_response

            return capo_lex_runtime_v2.types.put_session_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging(
                "PutSession", redact_input=_redact_input, redact_output=_redact_output
            ),
        )
        input_: capo_lex_runtime_v2.types.put_session_request.PutSessionRequest = {
            "bot_id": bot_id,
            "bot_alias_id": bot_alias_id,
            "locale_id": locale_id,
            "session_id": session_id,
            "session_state": session_state,
        }
        if messages is not None:
            input_["messages"] = messages
        if request_attributes is not None:
            input_["request_attributes"] = request_attributes
        if response_content_type is not None:
            input_["response_content_type"] = response_content_type

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        try:
            yield response.output
        finally:
            await response.response.aclose()

    async def recognize_text(
        self,
        bot_id: "capo_lex_runtime_v2.types.bot_identifier.BotIdentifier",
        bot_alias_id: "capo_lex_runtime_v2.types.bot_alias_identifier.BotAliasIdentifier",
        locale_id: "capo_lex_runtime_v2.types.locale_id.LocaleId",
        session_id: "capo_lex_runtime_v2.types.session_id.SessionId",
        text: "capo_lex_runtime_v2.types.text.Text",
        *,
        config_overrides: Optional[AsyncLexRuntimeV2ClientConfig] = None,
        session_state: Optional[
            "capo_lex_runtime_v2.types.session_state.SessionState"
        ] = None,
        request_attributes: Optional[
            "capo_lex_runtime_v2.types.string_map.StringMap"
        ] = None,
    ) -> "capo_lex_runtime_v2.types.recognize_text_response.RecognizeTextResponse":
        """<p>Sends user input to Amazon Lex V2. Client applications use this API to send requests to Amazon Lex V2 at runtime. Amazon Lex V2 then interprets the user input using the machine learning model that it build for the bot.</p> <p>In response, Amazon Lex V2 returns the next message to convey to the user and an optional response card to display.</p> <p>If the optional post-fulfillment response is specified, the messages are returned as follows. For more information, see <a href="https://docs.aws.amazon.com/lexv2/latest/dg/API_PostFulfillmentStatusSpecification.html">PostFulfillmentStatusSpecification</a>.</p> <ul> <li> <p> <b>Success message</b> - Returned if the Lambda function completes successfully and the intent state is fulfilled or ready fulfillment if the message is present.</p> </li> <li> <p> <b>Failed message</b> - The failed message is returned if the Lambda function throws an exception or if the Lambda function returns a failed intent state without a message.</p> </li> <li> <p> <b>Timeout message</b> - If you don't configure a timeout message and a timeout, and the Lambda function doesn't return within 30 seconds, the timeout message is returned. If you configure a timeout, the timeout message is returned when the period times out. </p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/lexv2/latest/dg/streaming-progress.html#progress-complete.html">Completion message</a>.</p>

        Args:
            bot_id (str): <p>The identifier of the bot that processes the request.</p>
            bot_alias_id (str): <p>The alias identifier in use for the bot that processes the request.</p>
            locale_id (str): <p>The locale where the session is in use.</p>
            session_id (str): <p>The identifier of the user session that is having the conversation.</p>
            text (str): <p>The text that the user entered. Amazon Lex V2 interprets this text.</p>
            session_state (capo_lex_runtime_v2.types.session_state.SessionState, optional): <p>The current state of the dialog between the user and the bot.</p>
            request_attributes (dict[str, str], optional): <p>Request-specific information passed between the client application and Amazon Lex V2 </p> <p>The namespace <code>x-amz-lex:</code> is reserved for special attributes. Don't create any request attributes with the prefix <code>x-amz-lex:</code>.</p>

        Raises:
            capo_lex_runtime_v2.errors.access_denied_exception.AccessDeniedException: <p></p>
            capo_lex_runtime_v2.errors.bad_gateway_exception.BadGatewayException: <p></p>
            capo_lex_runtime_v2.errors.conflict_exception.ConflictException: <p></p>
            capo_lex_runtime_v2.errors.dependency_failed_exception.DependencyFailedException: <p></p>
            capo_lex_runtime_v2.errors.internal_server_exception.InternalServerException: <p></p>
            capo_lex_runtime_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p></p>
            capo_lex_runtime_v2.errors.throttling_exception.ThrottlingException: <p></p>
            capo_lex_runtime_v2.errors.validation_exception.ValidationException: <p></p>
            capo_lex_runtime_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lex_runtime_v2.types.recognize_text_request.RecognizeTextRequest]",
        ) -> AsyncOperationResponse[
            "capo_lex_runtime_v2.types.recognize_text_response.RecognizeTextResponse"
        ]:
            import capo_lex_runtime_v2._operations.aws_deep_sense_run_time_service_api2_0.recognize_text

            (
                output,
                http_response,
            ) = await capo_lex_runtime_v2._operations.aws_deep_sense_run_time_service_api2_0.recognize_text.async_recognize_text(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_lex_runtime_v2.types.recognize_text_request.RecognizeTextRequest",
        ) -> dict[str, Any]:
            import capo_lex_runtime_v2.types.recognize_text_request

            return capo_lex_runtime_v2.types.recognize_text_request.redact_sensitive(
                input_
            )

        def _redact_output(
            output: "capo_lex_runtime_v2.types.recognize_text_response.RecognizeTextResponse",
        ) -> dict[str, Any]:
            import capo_lex_runtime_v2.types.recognize_text_response

            return capo_lex_runtime_v2.types.recognize_text_response.redact_sensitive(
                output
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging(
                "RecognizeText",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_lex_runtime_v2.types.recognize_text_request.RecognizeTextRequest = {
            "bot_id": bot_id,
            "bot_alias_id": bot_alias_id,
            "locale_id": locale_id,
            "session_id": session_id,
            "text": text,
        }
        if session_state is not None:
            input_["session_state"] = session_state
        if request_attributes is not None:
            input_["request_attributes"] = request_attributes

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    @asynccontextmanager
    async def recognize_utterance(
        self,
        bot_id: "capo_lex_runtime_v2.types.bot_identifier.BotIdentifier",
        bot_alias_id: "capo_lex_runtime_v2.types.bot_alias_identifier.BotAliasIdentifier",
        locale_id: "capo_lex_runtime_v2.types.locale_id.LocaleId",
        session_id: "capo_lex_runtime_v2.types.session_id.SessionId",
        request_content_type: "capo_lex_runtime_v2.types.non_empty_string.NonEmptyString",
        *,
        config_overrides: Optional[AsyncLexRuntimeV2ClientConfig] = None,
        session_state: Optional[
            "capo_lex_runtime_v2.types.sensitive_non_empty_string.SensitiveNonEmptyString"
        ] = None,
        request_attributes: Optional[
            "capo_lex_runtime_v2.types.sensitive_non_empty_string.SensitiveNonEmptyString"
        ] = None,
        response_content_type: Optional[
            "capo_lex_runtime_v2.types.non_empty_string.NonEmptyString"
        ] = None,
        input_stream: Optional[
            Body[AsyncIterator[bytes]] | AsyncIterator[bytes] | bytes
        ] = None,
    ) -> "AsyncGenerator[capo_lex_runtime_v2.types.recognize_utterance_response.RecognizeUtteranceResponse]":
        """<p>Sends user input to Amazon Lex V2. You can send text or speech. Clients use this API to send text and audio requests to Amazon Lex V2 at runtime. Amazon Lex V2 interprets the user input using the machine learning model built for the bot.</p> <p>The following request fields must be compressed with gzip and then base64 encoded before you send them to Amazon Lex V2. </p> <ul> <li> <p>requestAttributes</p> </li> <li> <p>sessionState</p> </li> </ul> <p>The following response fields are compressed using gzip and then base64 encoded by Amazon Lex V2. Before you can use these fields, you must decode and decompress them. </p> <ul> <li> <p>inputTranscript</p> </li> <li> <p>interpretations</p> </li> <li> <p>messages</p> </li> <li> <p>requestAttributes</p> </li> <li> <p>sessionState</p> </li> </ul> <p>The example contains a Java application that compresses and encodes a Java object to send to Amazon Lex V2, and a second that decodes and decompresses a response from Amazon Lex V2.</p> <p>If the optional post-fulfillment response is specified, the messages are returned as follows. For more information, see <a href="https://docs.aws.amazon.com/lexv2/latest/dg/API_PostFulfillmentStatusSpecification.html">PostFulfillmentStatusSpecification</a>.</p> <ul> <li> <p> <b>Success message</b> - Returned if the Lambda function completes successfully and the intent state is fulfilled or ready fulfillment if the message is present.</p> </li> <li> <p> <b>Failed message</b> - The failed message is returned if the Lambda function throws an exception or if the Lambda function returns a failed intent state without a message.</p> </li> <li> <p> <b>Timeout message</b> - If you don't configure a timeout message and a timeout, and the Lambda function doesn't return within 30 seconds, the timeout message is returned. If you configure a timeout, the timeout message is returned when the period times out. </p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/lexv2/latest/dg/streaming-progress.html#progress-complete.html">Completion message</a>.</p>

        Args:
            bot_id (str): <p>The identifier of the bot that should receive the request.</p>
            bot_alias_id (str): <p>The alias identifier in use for the bot that should receive the request.</p>
            locale_id (str): <p>The locale where the session is in use.</p>
            session_id (str): <p>The identifier of the session in use.</p>
            session_state (str, optional): <p>Sets the state of the session with the user. You can use this to set the current intent, attributes, context, and dialog action. Use the dialog action to determine the next step that Amazon Lex V2 should use in the conversation with the user.</p> <p>The <code>sessionState</code> field must be compressed using gzip and then base64 encoded before sending to Amazon Lex V2.</p>
            request_attributes (str, optional): <p>Request-specific information passed between the client application and Amazon Lex V2 </p> <p>The namespace <code>x-amz-lex:</code> is reserved for special attributes. Don't create any request attributes for prefix <code>x-amz-lex:</code>.</p> <p>The <code>requestAttributes</code> field must be compressed using gzip and then base64 encoded before sending to Amazon Lex V2.</p>
            request_content_type (str): <p>Indicates the format for audio input or that the content is text. The header must start with one of the following prefixes:</p> <ul> <li> <p>PCM format, audio data must be in little-endian byte order.</p> <ul> <li> <p>audio/l16; rate=16000; channels=1</p> </li> <li> <p>audio/x-l16; sample-rate=16000; channel-count=1</p> </li> <li> <p>audio/lpcm; sample-rate=8000; sample-size-bits=16; channel-count=1; is-big-endian=false</p> </li> </ul> </li> <li> <p>Opus format</p> <ul> <li> <p>audio/x-cbr-opus-with-preamble;preamble-size=0;bit-rate=256000;frame-size-milliseconds=4</p> </li> </ul> </li> <li> <p>Text format</p> <ul> <li> <p>text/plain; charset=utf-8</p> </li> </ul> </li> </ul>
            response_content_type (str, optional): <p>The message that Amazon Lex V2 returns in the response can be either text or speech based on the <code>responseContentType</code> value.</p> <ul> <li> <p>If the value is <code>text/plain;charset=utf-8</code>, Amazon Lex V2 returns text in the response.</p> </li> <li> <p>If the value begins with <code>audio/</code>, Amazon Lex V2 returns speech in the response. Amazon Lex V2 uses Amazon Polly to generate the speech using the configuration that you specified in the <code>responseContentType</code> parameter. For example, if you specify <code>audio/mpeg</code> as the value, Amazon Lex V2 returns speech in the MPEG format.</p> </li> <li> <p>If the value is <code>audio/pcm</code>, the speech returned is <code>audio/pcm</code> at 16 KHz in 16-bit, little-endian format.</p> </li> <li> <p>The following are the accepted values:</p> <ul> <li> <p>audio/mpeg</p> </li> <li> <p>audio/ogg</p> </li> <li> <p>audio/pcm (16 KHz)</p> </li> <li> <p>audio/* (defaults to mpeg)</p> </li> <li> <p>text/plain; charset=utf-8</p> </li> </ul> </li> </ul>
            input_stream (Body[AsyncIterator[bytes]] | AsyncIterator[bytes] | bytes, optional): <p>User input in PCM or Opus audio format or text format as described in the <code>requestContentType</code> parameter.</p>

        Raises:
            capo_lex_runtime_v2.errors.access_denied_exception.AccessDeniedException: <p></p>
            capo_lex_runtime_v2.errors.bad_gateway_exception.BadGatewayException: <p></p>
            capo_lex_runtime_v2.errors.conflict_exception.ConflictException: <p></p>
            capo_lex_runtime_v2.errors.dependency_failed_exception.DependencyFailedException: <p></p>
            capo_lex_runtime_v2.errors.internal_server_exception.InternalServerException: <p></p>
            capo_lex_runtime_v2.errors.resource_not_found_exception.ResourceNotFoundException: <p></p>
            capo_lex_runtime_v2.errors.throttling_exception.ThrottlingException: <p></p>
            capo_lex_runtime_v2.errors.validation_exception.ValidationException: <p></p>
            capo_lex_runtime_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lex_runtime_v2.types.recognize_utterance_request.RecognizeUtteranceRequest]",
        ) -> AsyncOperationResponse[
            "capo_lex_runtime_v2.types.recognize_utterance_response.RecognizeUtteranceResponse"
        ]:
            import capo_lex_runtime_v2._operations.aws_deep_sense_run_time_service_api2_0.recognize_utterance

            (
                output,
                http_response,
            ) = await capo_lex_runtime_v2._operations.aws_deep_sense_run_time_service_api2_0.recognize_utterance.async_recognize_utterance(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_lex_runtime_v2.types.recognize_utterance_request.RecognizeUtteranceRequest",
        ) -> dict[str, Any]:
            import capo_lex_runtime_v2.types.recognize_utterance_request

            return (
                capo_lex_runtime_v2.types.recognize_utterance_request.redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_lex_runtime_v2.types.recognize_utterance_response.RecognizeUtteranceResponse",
        ) -> dict[str, Any]:
            import capo_lex_runtime_v2.types.recognize_utterance_response

            return (
                capo_lex_runtime_v2.types.recognize_utterance_response.redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging(
                "RecognizeUtterance",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_lex_runtime_v2.types.recognize_utterance_request.RecognizeUtteranceRequest = {
            "bot_id": bot_id,
            "bot_alias_id": bot_alias_id,
            "locale_id": locale_id,
            "session_id": session_id,
            "request_content_type": request_content_type,
        }
        if session_state is not None:
            input_["session_state"] = session_state
        if request_attributes is not None:
            input_["request_attributes"] = request_attributes
        if response_content_type is not None:
            input_["response_content_type"] = response_content_type
        if input_stream is not None:
            input_["input_stream"] = ensure_async_iterator(input_stream)

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        try:
            yield response.output
        finally:
            await response.response.aclose()

    @asynccontextmanager
    async def start_conversation(
        self,
        bot_id: "capo_lex_runtime_v2.types.bot_identifier.BotIdentifier",
        bot_alias_id: "capo_lex_runtime_v2.types.bot_alias_identifier.BotAliasIdentifier",
        locale_id: "capo_lex_runtime_v2.types.locale_id.LocaleId",
        session_id: "capo_lex_runtime_v2.types.session_id.SessionId",
        request_event_stream: "AsyncIterator[capo_lex_runtime_v2.types.start_conversation_request_event_stream._StartConversationRequestEventStream] | capo_lex_runtime_v2.types.start_conversation_request_event_stream._StartConversationRequestEventStream",
        *,
        config_overrides: Optional[AsyncLexRuntimeV2ClientConfig] = None,
        conversation_mode: Optional[
            "capo_lex_runtime_v2.types.conversation_mode.ConversationMode"
        ] = None,
    ) -> "AsyncGenerator[capo_lex_runtime_v2.types.start_conversation_response.StartConversationResponse]":
        """<p>Starts an HTTP/2 bidirectional event stream that enables you to send audio, text, or DTMF input in real time. After your application starts a conversation, users send input to Amazon Lex V2 as a stream of events. Amazon Lex V2 processes the incoming events and responds with streaming text or audio events. </p> <p>Audio input must be in the following format: <code>audio/lpcm sample-rate=8000 sample-size-bits=16 channel-count=1; is-big-endian=false</code>.</p> <p>If the optional post-fulfillment response is specified, the messages are returned as follows. For more information, see <a href="https://docs.aws.amazon.com/lexv2/latest/dg/API_PostFulfillmentStatusSpecification.html">PostFulfillmentStatusSpecification</a>.</p> <ul> <li> <p> <b>Success message</b> - Returned if the Lambda function completes successfully and the intent state is fulfilled or ready fulfillment if the message is present.</p> </li> <li> <p> <b>Failed message</b> - The failed message is returned if the Lambda function throws an exception or if the Lambda function returns a failed intent state without a message.</p> </li> <li> <p> <b>Timeout message</b> - If you don't configure a timeout message and a timeout, and the Lambda function doesn't return within 30 seconds, the timeout message is returned. If you configure a timeout, the timeout message is returned when the period times out. </p> </li> </ul> <p>For more information, see <a href="https://docs.aws.amazon.com/lexv2/latest/dg/streaming-progress.html#progress-complete.html">Completion message</a>.</p> <p>If the optional update message is configured, it is played at the specified frequency while the Lambda function is running and the update message state is active. If the fulfillment update message is not active, the Lambda function runs with a 30 second timeout. </p> <p>For more information, see <a href="https://docs.aws.amazon.com/lexv2/latest/dg/streaming-progress.html#progress-update.html">Update message </a> </p> <p>The <code>StartConversation</code> operation is supported only in the following SDKs: </p> <ul> <li> <p> <a href="https://docs.aws.amazon.com/goto/SdkForCpp/runtime.lex.v2-2020-08-07/StartConversation">AWS SDK for C++</a> </p> </li> <li> <p> <a href="https://docs.aws.amazon.com/goto/SdkForJavaV2/runtime.lex.v2-2020-08-07/StartConversation">AWS SDK for Java V2</a> </p> </li> <li> <p> <a href="https://docs.aws.amazon.com/goto/SdkForRubyV3/runtime.lex.v2-2020-08-07/StartConversation">AWS SDK for Ruby V3</a> </p> </li> </ul>

        Args:
            bot_id (str): <p>The identifier of the bot to process the request.</p>
            bot_alias_id (str): <p>The alias identifier in use for the bot that processes the request.</p>
            locale_id (str): <p>The locale where the session is in use.</p>
            session_id (str): <p>The identifier of the user session that is having the conversation.</p>
            conversation_mode (capo_lex_runtime_v2.types.conversation_mode.ConversationMode, optional): <p>The conversation type that you are using the Amazon Lex V2. If the conversation mode is <code>AUDIO</code> you can send both audio and DTMF information. If the mode is <code>TEXT</code> you can only send text.</p>
            request_event_stream (AsyncIterator[capo_lex_runtime_v2.types.start_conversation_request_event_stream._StartConversationRequestEventStream] | capo_lex_runtime_v2.types.start_conversation_request_event_stream._StartConversationRequestEventStream): <p>Represents the stream of events to Amazon Lex V2 from your application. The events are encoded as HTTP/2 data frames.</p>

        Raises:
            capo_lex_runtime_v2.errors.access_denied_exception.AccessDeniedException: <p></p>
            capo_lex_runtime_v2.errors.internal_server_exception.InternalServerException: <p></p>
            capo_lex_runtime_v2.errors.throttling_exception.ThrottlingException: <p></p>
            capo_lex_runtime_v2.errors.validation_exception.ValidationException: <p></p>
            capo_lex_runtime_v2.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lex_runtime_v2.types.start_conversation_request.StartConversationRequest]",
        ) -> AsyncOperationResponse[
            "capo_lex_runtime_v2.types.start_conversation_response.StartConversationResponse"
        ]:
            import capo_lex_runtime_v2._operations.aws_deep_sense_run_time_service_api2_0.start_conversation

            (
                output,
                http_response,
            ) = await capo_lex_runtime_v2._operations.aws_deep_sense_run_time_service_api2_0.start_conversation.async_start_conversation(
                req.options, req.input
            )
            awatch_event_stream(output, "response_event_stream", req.options)
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_lex_runtime_v2.types.start_conversation_request.StartConversationRequest",
        ) -> dict[str, Any]:
            import capo_lex_runtime_v2.types.start_conversation_request

            return (
                capo_lex_runtime_v2.types.start_conversation_request.redact_sensitive(
                    input_
                )
            )

        def _redact_output(
            output: "capo_lex_runtime_v2.types.start_conversation_response.StartConversationResponse",
        ) -> dict[str, Any]:
            import capo_lex_runtime_v2.types.start_conversation_response

            return (
                capo_lex_runtime_v2.types.start_conversation_response.redact_sensitive(
                    output
                )
            )

        interceptors_, options_ = self.operation_options(
            config_overrides,
            OperationLogging(
                "StartConversation",
                redact_input=_redact_input,
                redact_output=_redact_output,
            ),
        )
        input_: capo_lex_runtime_v2.types.start_conversation_request.StartConversationRequest = {
            "bot_id": bot_id,
            "bot_alias_id": bot_alias_id,
            "locale_id": locale_id,
            "session_id": session_id,
            "request_event_stream": ensure_async_iterator(request_event_stream),
        }
        if conversation_mode is not None:
            input_["conversation_mode"] = conversation_mode

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        try:
            yield response.output
        finally:
            await response.response.aclose()

    async def __aenter__(self) -> Self:
        return self

    async def __aexit__(self, exc_type: Any, exc: Any, tb: Any):
        await self._client.aclose()

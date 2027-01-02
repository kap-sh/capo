from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from capo_redshift_serverless._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_redshift_serverless.types.config_parameter_list
    import capo_redshift_serverless.types.get_express_configuration_request
    import capo_redshift_serverless.types.get_express_configuration_response
    import capo_redshift_serverless.types.logging_configuration
    import capo_redshift_serverless.types.update_express_configuration_request
    import capo_redshift_serverless.types.update_express_configuration_response
    from capo_redshift_serverless._services.async_redshift_serverless import (
        AsyncRedshiftServerlessClient,
        AsyncRedshiftServerlessClientConfig,
    )
    from capo_redshift_serverless._services.redshift_serverless import (
        RedshiftServerlessClient,
        RedshiftServerlessClientConfig,
    )


class ExpressConfigurationResource:
    def __init__(self, service: RedshiftServerlessClient) -> None:
        self._service = service

    def get_express_configuration(
        self, *, config_overrides: Optional[RedshiftServerlessClientConfig] = None
    ) -> "capo_redshift_serverless.types.get_express_configuration_response.GetExpressConfigurationResponse":
        """<p>Returns the configuration of Amazon Redshift Serverless with express configuration. The first call in an Amazon Web Services account and Amazon Web Services Region activates Amazon Redshift Serverless with express configuration in that Region. To use this operation, you must have the <code>redshift-serverless:GetExpressConfiguration</code> permission, and the <code>iam:CreateServiceLinkedRole</code> permission if the account doesn't already have the Amazon Redshift service-linked role.</p>

        Raises:
            capo_redshift_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_redshift_serverless.errors.conflict_exception.ConflictException: <p>The submitted action has conflicts.</p>
            capo_redshift_serverless.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_redshift_serverless.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_redshift_serverless.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_redshift_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_redshift_serverless.types.get_express_configuration_request.GetExpressConfigurationRequest]",
        ) -> OperationResponse[
            "capo_redshift_serverless.types.get_express_configuration_response.GetExpressConfigurationResponse"
        ]:
            import capo_redshift_serverless._operations.redshift_serverless.get_express_configuration

            output, http_response = (
                capo_redshift_serverless._operations.redshift_serverless.get_express_configuration.get_express_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetExpressConfiguration")
        )
        input_: capo_redshift_serverless.types.get_express_configuration_request.GetExpressConfigurationRequest = {}

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_express_configuration(
        self,
        *,
        config_overrides: Optional[RedshiftServerlessClientConfig] = None,
        config_parameters: Optional[
            "capo_redshift_serverless.types.config_parameter_list.ConfigParameterList"
        ] = None,
        max_capacity: Optional[int] = None,
        logging_configuration: Optional[
            "capo_redshift_serverless.types.logging_configuration.LoggingConfiguration"
        ] = None,
    ) -> "capo_redshift_serverless.types.update_express_configuration_response.UpdateExpressConfigurationResponse":
        """<p>Updates the configuration of Amazon Redshift Serverless with express configuration. Each request can update only one of <code>configParameters</code>, <code>maxCapacity</code>, or <code>loggingConfiguration</code>.</p>

        Args:
            config_parameters (list[capo_redshift_serverless.types.config_parameter.ConfigParameter], optional): <p>An array of parameters to set for advanced control over a database. The update merges with the current parameters: a parameter that you leave out of the request keeps its current value. You can set the following parameters:</p> <ul> <li> <p> <code>datestyle</code>, <code>enable_case_sensitive_identifier</code>, <code>enable_large_strings_opt_in</code>, <code>enable_user_activity_logging</code>, <code>query_group</code>, <code>search_path</code>, and <code>use_fips_ssl</code>.</p> </li> <li> <p>Query monitoring rules. To remove a rule, set its value to <code>-1</code>. Setting <code>max_query_execution_time</code> to <code>-1</code> also removes its default limit. The rules and their valid ranges are as follows:</p> <ul> <li> <p> <code>max_io_skew</code> – 0–99</p> </li> <li> <p> <code>max_join_row_count</code> – 0–999,999,999,999,999</p> </li> <li> <p> <code>max_nested_loop_join_row_count</code> – 0–999,999,999,999,999</p> </li> <li> <p> <code>max_query_blocks_read</code> – 0–1,048,575 (1 MB blocks)</p> </li> <li> <p> <code>max_query_execution_time</code> – 0–86,399 seconds (default <code>14400</code>)</p> </li> <li> <p> <code>max_query_queue_time</code> – 0–86,399 seconds</p> </li> <li> <p> <code>max_query_temp_blocks_to_disk</code> – 0–319,815,679 (1 MB blocks)</p> </li> <li> <p> <code>max_return_row_count</code> – 0–999,999,999,999,999</p> </li> <li> <p> <code>max_scan_row_count</code> – 0–999,999,999,999,999</p> </li> </ul> </li> </ul> <p>The following parameters, which Amazon Redshift Serverless supports, aren't supported on the express configuration: <code>wlm_json_configuration</code>, <code>require_ssl</code>, <code>max_query_cpu_time</code>, <code>max_query_cpu_usage_percent</code>, and <code>max_cpu_skew</code>. TLS is always required.</p>
            max_capacity (int, optional): <p>The maximum capacity that Amazon Redshift Serverless with express configuration uses to serve queries, in Redshift Processing Units (RPUs). Valid values are 64–1024, in multiples of 8. To remove a previously set maximum capacity, specify <code>-1</code>. Without a maximum capacity, capacity scales up to 512 RPUs.</p>
            logging_configuration (capo_redshift_serverless.types.logging_configuration.LoggingConfiguration, optional): <p>The logging configuration to update: either the audit logs exported to Amazon CloudWatch, or publishing system tables to Amazon S3 Tables. You can change only one of the two in a single request.</p>

        Raises:
            capo_redshift_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_redshift_serverless.errors.conflict_exception.ConflictException: <p>The submitted action has conflicts.</p>
            capo_redshift_serverless.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_redshift_serverless.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_redshift_serverless.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_redshift_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_redshift_serverless.types.update_express_configuration_request.UpdateExpressConfigurationRequest]",
        ) -> OperationResponse[
            "capo_redshift_serverless.types.update_express_configuration_response.UpdateExpressConfigurationResponse"
        ]:
            import capo_redshift_serverless._operations.redshift_serverless.update_express_configuration

            output, http_response = (
                capo_redshift_serverless._operations.redshift_serverless.update_express_configuration.update_express_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateExpressConfiguration")
        )
        input_: capo_redshift_serverless.types.update_express_configuration_request.UpdateExpressConfigurationRequest = {}
        if config_parameters is not None:
            input_["config_parameters"] = config_parameters
        if max_capacity is not None:
            input_["max_capacity"] = max_capacity
        if logging_configuration is not None:
            input_["logging_configuration"] = logging_configuration

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncExpressConfigurationResource:
    def __init__(self, service: AsyncRedshiftServerlessClient) -> None:
        self._service = service

    async def get_express_configuration(
        self, *, config_overrides: Optional[AsyncRedshiftServerlessClientConfig] = None
    ) -> "capo_redshift_serverless.types.get_express_configuration_response.GetExpressConfigurationResponse":
        """<p>Returns the configuration of Amazon Redshift Serverless with express configuration. The first call in an Amazon Web Services account and Amazon Web Services Region activates Amazon Redshift Serverless with express configuration in that Region. To use this operation, you must have the <code>redshift-serverless:GetExpressConfiguration</code> permission, and the <code>iam:CreateServiceLinkedRole</code> permission if the account doesn't already have the Amazon Redshift service-linked role.</p>

        Raises:
            capo_redshift_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_redshift_serverless.errors.conflict_exception.ConflictException: <p>The submitted action has conflicts.</p>
            capo_redshift_serverless.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_redshift_serverless.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_redshift_serverless.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_redshift_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_redshift_serverless.types.get_express_configuration_request.GetExpressConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_redshift_serverless.types.get_express_configuration_response.GetExpressConfigurationResponse"
        ]:
            import capo_redshift_serverless._operations.redshift_serverless.get_express_configuration

            (
                output,
                http_response,
            ) = await capo_redshift_serverless._operations.redshift_serverless.get_express_configuration.async_get_express_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetExpressConfiguration")
        )
        input_: capo_redshift_serverless.types.get_express_configuration_request.GetExpressConfigurationRequest = {}

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_express_configuration(
        self,
        *,
        config_overrides: Optional[AsyncRedshiftServerlessClientConfig] = None,
        config_parameters: Optional[
            "capo_redshift_serverless.types.config_parameter_list.ConfigParameterList"
        ] = None,
        max_capacity: Optional[int] = None,
        logging_configuration: Optional[
            "capo_redshift_serverless.types.logging_configuration.LoggingConfiguration"
        ] = None,
    ) -> "capo_redshift_serverless.types.update_express_configuration_response.UpdateExpressConfigurationResponse":
        """<p>Updates the configuration of Amazon Redshift Serverless with express configuration. Each request can update only one of <code>configParameters</code>, <code>maxCapacity</code>, or <code>loggingConfiguration</code>.</p>

        Args:
            config_parameters (list[capo_redshift_serverless.types.config_parameter.ConfigParameter], optional): <p>An array of parameters to set for advanced control over a database. The update merges with the current parameters: a parameter that you leave out of the request keeps its current value. You can set the following parameters:</p> <ul> <li> <p> <code>datestyle</code>, <code>enable_case_sensitive_identifier</code>, <code>enable_large_strings_opt_in</code>, <code>enable_user_activity_logging</code>, <code>query_group</code>, <code>search_path</code>, and <code>use_fips_ssl</code>.</p> </li> <li> <p>Query monitoring rules. To remove a rule, set its value to <code>-1</code>. Setting <code>max_query_execution_time</code> to <code>-1</code> also removes its default limit. The rules and their valid ranges are as follows:</p> <ul> <li> <p> <code>max_io_skew</code> – 0–99</p> </li> <li> <p> <code>max_join_row_count</code> – 0–999,999,999,999,999</p> </li> <li> <p> <code>max_nested_loop_join_row_count</code> – 0–999,999,999,999,999</p> </li> <li> <p> <code>max_query_blocks_read</code> – 0–1,048,575 (1 MB blocks)</p> </li> <li> <p> <code>max_query_execution_time</code> – 0–86,399 seconds (default <code>14400</code>)</p> </li> <li> <p> <code>max_query_queue_time</code> – 0–86,399 seconds</p> </li> <li> <p> <code>max_query_temp_blocks_to_disk</code> – 0–319,815,679 (1 MB blocks)</p> </li> <li> <p> <code>max_return_row_count</code> – 0–999,999,999,999,999</p> </li> <li> <p> <code>max_scan_row_count</code> – 0–999,999,999,999,999</p> </li> </ul> </li> </ul> <p>The following parameters, which Amazon Redshift Serverless supports, aren't supported on the express configuration: <code>wlm_json_configuration</code>, <code>require_ssl</code>, <code>max_query_cpu_time</code>, <code>max_query_cpu_usage_percent</code>, and <code>max_cpu_skew</code>. TLS is always required.</p>
            max_capacity (int, optional): <p>The maximum capacity that Amazon Redshift Serverless with express configuration uses to serve queries, in Redshift Processing Units (RPUs). Valid values are 64–1024, in multiples of 8. To remove a previously set maximum capacity, specify <code>-1</code>. Without a maximum capacity, capacity scales up to 512 RPUs.</p>
            logging_configuration (capo_redshift_serverless.types.logging_configuration.LoggingConfiguration, optional): <p>The logging configuration to update: either the audit logs exported to Amazon CloudWatch, or publishing system tables to Amazon S3 Tables. You can change only one of the two in a single request.</p>

        Raises:
            capo_redshift_serverless.errors.access_denied_exception.AccessDeniedException: <p>You do not have sufficient access to perform this action.</p>
            capo_redshift_serverless.errors.conflict_exception.ConflictException: <p>The submitted action has conflicts.</p>
            capo_redshift_serverless.errors.internal_server_exception.InternalServerException: <p>The request processing has failed because of an unknown error, exception or failure.</p>
            capo_redshift_serverless.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource could not be found.</p>
            capo_redshift_serverless.errors.validation_exception.ValidationException: <p>The input failed to satisfy the constraints specified by an Amazon Web Services service.</p>
            capo_redshift_serverless.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_redshift_serverless.types.update_express_configuration_request.UpdateExpressConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_redshift_serverless.types.update_express_configuration_response.UpdateExpressConfigurationResponse"
        ]:
            import capo_redshift_serverless._operations.redshift_serverless.update_express_configuration

            (
                output,
                http_response,
            ) = await capo_redshift_serverless._operations.redshift_serverless.update_express_configuration.async_update_express_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateExpressConfiguration")
        )
        input_: capo_redshift_serverless.types.update_express_configuration_request.UpdateExpressConfigurationRequest = {}
        if config_parameters is not None:
            input_["config_parameters"] = config_parameters
        if max_capacity is not None:
            input_["max_capacity"] = max_capacity
        if logging_configuration is not None:
            input_["logging_configuration"] = logging_configuration

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

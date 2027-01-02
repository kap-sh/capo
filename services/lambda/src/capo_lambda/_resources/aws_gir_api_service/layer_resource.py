from __future__ import annotations

from typing import TYPE_CHECKING, Optional

import capo_lambda._auth._signers
import capo_lambda._auth._sigv4
from capo_lambda._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_lambda.types.architecture
    import capo_lambda.types.create_layer_request
    import capo_lambda.types.create_layer_response
    import capo_lambda.types.delete_layer_request
    import capo_lambda.types.delete_layer_response
    import capo_lambda.types.description
    import capo_lambda.types.get_layer_request
    import capo_lambda.types.get_layer_response
    import capo_lambda.types.layer_name_or_arn
    import capo_lambda.types.layer_state_filters
    import capo_lambda.types.layers_list_item
    import capo_lambda.types.list_layers_request
    import capo_lambda.types.list_layers_response
    import capo_lambda.types.max_layer_list_items
    import capo_lambda.types.runtime
    import capo_lambda.types.string
    import capo_lambda.types.tags
    import capo_lambda.types.update_layer_request
    import capo_lambda.types.update_layer_response
    from capo_lambda._services._lambda import LambdaClient, LambdaClientConfig
    from capo_lambda._services.async__lambda import (
        AsyncLambdaClient,
        AsyncLambdaClientConfig,
    )


class LayerResource:
    def __init__(self, service: LambdaClient) -> None:
        self._service = service

    def put(
        self,
        *,
        layer_name: "capo_lambda.types.layer_name_or_arn.LayerNameOrArn",
        config_overrides: Optional[LambdaClientConfig] = None,
        description: Optional["capo_lambda.types.description.Description"] = None,
        tags: Optional["capo_lambda.types.tags.Tags"] = None,
    ) -> "capo_lambda.types.create_layer_response.CreateLayerResponse":
        """<p>Creates an <a href="https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html">Lambda layer</a> resource. You can add a description and tags to the layer. You can use tags with attribute-based access control (ABAC) to control access to the layer and its versions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_attribute-based-access-control.html">Define permissions based on attributes with ABAC authorization</a>. To add a version to the layer, use <a>PublishLayerVersion</a>.</p> <p>If the layer name has versions but no layer resource, those versions become versions of the new layer. Lambda uses the layer's tags for ABAC on requests for those versions. The versions and their permissions don't change. If a layer with this name already exists, <code>CreateLayer</code> returns <code>ResourceConflictException</code>.</p> <p>The layer's <code>State</code> is <code>Pending</code> until the layer is ready. Use <a>GetLayer</a> to check when the <code>State</code> is <code>Active</code>.</p>

        Args:
            layer_name (str): <p>The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.</p>
            description (str, optional): <p>A description of the layer.</p>
            tags (dict[str, str], optional): <p>A list of tags to apply to the layer.</p>

        Raises:
            capo_lambda.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid.</p>
            capo_lambda.errors.resource_conflict_exception.ResourceConflictException: <p>The resource already exists, or another operation is in progress.</p>
            capo_lambda.errors.service_exception.ServiceException: <p>The Lambda service encountered an internal error.</p>
            capo_lambda.errors.too_many_requests_exception.TooManyRequestsException: <p>The request throughput limit was exceeded. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#api-requests">Lambda quotas</a>.</p>
            capo_lambda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_lambda.types.create_layer_request.CreateLayerRequest]",
        ) -> OperationResponse[
            "capo_lambda.types.create_layer_response.CreateLayerResponse"
        ]:
            import capo_lambda._operations.aws_gir_api_service.create_layer

            output, http_response = (
                capo_lambda._operations.aws_gir_api_service.create_layer.create_layer(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateLayer")
        )
        input_: capo_lambda.types.create_layer_request.CreateLayerRequest = {
            "layer_name": layer_name
        }
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def read(
        self,
        *,
        layer_name: "capo_lambda.types.layer_name_or_arn.LayerNameOrArn",
        config_overrides: Optional[LambdaClientConfig] = None,
    ) -> "capo_lambda.types.get_layer_response.GetLayerResponse":
        """<p>Gets information about an <a href="https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html">Lambda layer</a> resource, including its state and description. To get information about a version of the layer, use <a>GetLayerVersion</a>.</p> <p>If the layer name has versions but no layer resource, GetLayer returns <code>ResourceNotFoundException</code>. To get information about those versions, use <a>ListLayerVersions</a> and <a>GetLayerVersion</a>.</p>

        Args:
            layer_name (str): <p>The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.</p>

        Raises:
            capo_lambda.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid.</p>
            capo_lambda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request does not exist.</p>
            capo_lambda.errors.service_exception.ServiceException: <p>The Lambda service encountered an internal error.</p>
            capo_lambda.errors.too_many_requests_exception.TooManyRequestsException: <p>The request throughput limit was exceeded. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#api-requests">Lambda quotas</a>.</p>
            capo_lambda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_lambda.types.get_layer_request.GetLayerRequest]",
        ) -> OperationResponse["capo_lambda.types.get_layer_response.GetLayerResponse"]:
            import capo_lambda._operations.aws_gir_api_service.get_layer

            output, http_response = (
                capo_lambda._operations.aws_gir_api_service.get_layer.get_layer(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetLayer")
        )
        input_: capo_lambda.types.get_layer_request.GetLayerRequest = {
            "layer_name": layer_name
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update(
        self,
        *,
        layer_name: "capo_lambda.types.layer_name_or_arn.LayerNameOrArn",
        config_overrides: Optional[LambdaClientConfig] = None,
        description: Optional["capo_lambda.types.description.Description"] = None,
    ) -> "capo_lambda.types.update_layer_response.UpdateLayerResponse":
        """<p>Updates the description of an <a href="https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html">Lambda layer</a> resource. The layer must be in the <code>Active</code> state. To change the layer's tags, use <a>TagResource</a>.</p> <p>The layer's <code>LastUpdateStatus</code> is <code>InProgress</code> until the update finishes. Use <a>GetLayer</a> to check when the <code>LastUpdateStatus</code> is <code>Successful</code>.</p>

        Args:
            layer_name (str): <p>The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.</p>
            description (str, optional): <p>A description of the layer. If you don't specify a description, Lambda keeps the current one. To remove the description, specify an empty string.</p>

        Raises:
            capo_lambda.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid.</p>
            capo_lambda.errors.resource_conflict_exception.ResourceConflictException: <p>The resource already exists, or another operation is in progress.</p>
            capo_lambda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request does not exist.</p>
            capo_lambda.errors.service_exception.ServiceException: <p>The Lambda service encountered an internal error.</p>
            capo_lambda.errors.too_many_requests_exception.TooManyRequestsException: <p>The request throughput limit was exceeded. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#api-requests">Lambda quotas</a>.</p>
            capo_lambda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_lambda.types.update_layer_request.UpdateLayerRequest]",
        ) -> OperationResponse[
            "capo_lambda.types.update_layer_response.UpdateLayerResponse"
        ]:
            import capo_lambda._operations.aws_gir_api_service.update_layer

            output, http_response = (
                capo_lambda._operations.aws_gir_api_service.update_layer.update_layer(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateLayer")
        )
        input_: capo_lambda.types.update_layer_request.UpdateLayerRequest = {
            "layer_name": layer_name
        }
        if description is not None:
            input_["description"] = description

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def delete(
        self,
        *,
        layer_name: "capo_lambda.types.layer_name_or_arn.LayerNameOrArn",
        config_overrides: Optional[LambdaClientConfig] = None,
    ) -> "capo_lambda.types.delete_layer_response.DeleteLayerResponse":
        """<p>Deletes an <a href="https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html">Lambda layer</a> resource and all of its versions. Lambda also deletes the permissions of each version and the tags of the layer.</p> <p>The layer enters the <code>Deleting</code> state and might not be deleted immediately. You can't recover a deleted layer. After you delete a layer, it can take several minutes before you can create a layer with the same name. If the layer name has versions but no layer resource, <code>DeleteLayer</code> returns <code>ResourceNotFoundException</code>.</p>

        Args:
            layer_name (str): <p>The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.</p>

        Raises:
            capo_lambda.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid.</p>
            capo_lambda.errors.resource_conflict_exception.ResourceConflictException: <p>The resource already exists, or another operation is in progress.</p>
            capo_lambda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request does not exist.</p>
            capo_lambda.errors.service_exception.ServiceException: <p>The Lambda service encountered an internal error.</p>
            capo_lambda.errors.too_many_requests_exception.TooManyRequestsException: <p>The request throughput limit was exceeded. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#api-requests">Lambda quotas</a>.</p>
            capo_lambda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_lambda.types.delete_layer_request.DeleteLayerRequest]",
        ) -> OperationResponse[
            "capo_lambda.types.delete_layer_response.DeleteLayerResponse"
        ]:
            import capo_lambda._operations.aws_gir_api_service.delete_layer

            output, http_response = (
                capo_lambda._operations.aws_gir_api_service.delete_layer.delete_layer(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteLayer")
        )
        input_: capo_lambda.types.delete_layer_request.DeleteLayerRequest = {
            "layer_name": layer_name
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list(
        self,
        *,
        config_overrides: Optional[LambdaClientConfig] = None,
        compatible_architecture: Optional[
            "capo_lambda.types.architecture.Architecture"
        ] = None,
        compatible_runtime: Optional["capo_lambda.types.runtime.Runtime"] = None,
        marker: Optional["capo_lambda.types.string.String"] = None,
        max_items: Optional[
            "capo_lambda.types.max_layer_list_items.MaxLayerListItems"
        ] = None,
        states: Optional[
            "capo_lambda.types.layer_state_filters.LayerStateFilters"
        ] = None,
    ) -> "capo_lambda.types.list_layers_response.ListLayersResponse":
        """<p>Lists <a href="https://docs.aws.amazon.com/lambda/latest/dg/invocation-layers.html">Lambda layers</a> and shows information about the latest version of each. Specify a <a href="https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html">runtime identifier</a> to list only layers that indicate that they're compatible with that runtime. Specify a compatible architecture to include only layers that are compatible with that <a href="https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html">instruction set architecture</a>.</p>

        Args:
            compatible_architecture (capo_lambda.types.architecture.Architecture, optional): <p>The compatible <a href="https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html">instruction set architecture</a>.</p>
            compatible_runtime (capo_lambda.types.runtime.Runtime, optional): <p>A runtime identifier.</p> <p>The following list includes deprecated runtimes. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels">Runtime use after deprecation</a>.</p> <p>For a list of all currently supported runtimes, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported">Supported runtimes</a>.</p>
            marker (str, optional): <p>A pagination token returned by a previous call.</p>
            max_items (int, optional): <p>The maximum number of layers to return.</p>
            states (list[capo_lambda.types.layer_state_filter.LayerStateFilter], optional): <p>Filters the list by layer state. Use <code>None</code> to list only layers that have versions but no layer resource. If you don't specify a state, the list includes every layer, including layers that have versions but no layer resource.</p>

        Raises:
            capo_lambda.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid.</p>
            capo_lambda.errors.service_exception.ServiceException: <p>The Lambda service encountered an internal error.</p>
            capo_lambda.errors.too_many_requests_exception.TooManyRequestsException: <p>The request throughput limit was exceeded. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#api-requests">Lambda quotas</a>.</p>
            capo_lambda.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list the layers that are compatible with your function's runtime
            The following example returns information about layers that are compatible with the Python 3.7 runtime.

            >>> client.list(compatible_runtime='python3.7')
        """

        def _handler(
            req: "OperationRequest[capo_lambda.types.list_layers_request.ListLayersRequest]",
        ) -> OperationResponse[
            "capo_lambda.types.list_layers_response.ListLayersResponse"
        ]:
            import capo_lambda._operations.aws_gir_api_service.list_layers

            output, http_response = (
                capo_lambda._operations.aws_gir_api_service.list_layers.list_layers(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListLayers")
        )
        input_: capo_lambda.types.list_layers_request.ListLayersRequest = {}
        if compatible_architecture is not None:
            input_["compatible_architecture"] = compatible_architecture
        if compatible_runtime is not None:
            input_["compatible_runtime"] = compatible_runtime
        if marker is not None:
            input_["marker"] = marker
        if max_items is not None:
            input_["max_items"] = max_items
        if states is not None:
            input_["states"] = states

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncLayerResource:
    def __init__(self, service: AsyncLambdaClient) -> None:
        self._service = service

    async def put(
        self,
        *,
        layer_name: "capo_lambda.types.layer_name_or_arn.LayerNameOrArn",
        config_overrides: Optional[AsyncLambdaClientConfig] = None,
        description: Optional["capo_lambda.types.description.Description"] = None,
        tags: Optional["capo_lambda.types.tags.Tags"] = None,
    ) -> "capo_lambda.types.create_layer_response.CreateLayerResponse":
        """<p>Creates an <a href="https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html">Lambda layer</a> resource. You can add a description and tags to the layer. You can use tags with attribute-based access control (ABAC) to control access to the layer and its versions. For more information, see <a href="https://docs.aws.amazon.com/IAM/latest/UserGuide/introduction_attribute-based-access-control.html">Define permissions based on attributes with ABAC authorization</a>. To add a version to the layer, use <a>PublishLayerVersion</a>.</p> <p>If the layer name has versions but no layer resource, those versions become versions of the new layer. Lambda uses the layer's tags for ABAC on requests for those versions. The versions and their permissions don't change. If a layer with this name already exists, <code>CreateLayer</code> returns <code>ResourceConflictException</code>.</p> <p>The layer's <code>State</code> is <code>Pending</code> until the layer is ready. Use <a>GetLayer</a> to check when the <code>State</code> is <code>Active</code>.</p>

        Args:
            layer_name (str): <p>The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.</p>
            description (str, optional): <p>A description of the layer.</p>
            tags (dict[str, str], optional): <p>A list of tags to apply to the layer.</p>

        Raises:
            capo_lambda.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid.</p>
            capo_lambda.errors.resource_conflict_exception.ResourceConflictException: <p>The resource already exists, or another operation is in progress.</p>
            capo_lambda.errors.service_exception.ServiceException: <p>The Lambda service encountered an internal error.</p>
            capo_lambda.errors.too_many_requests_exception.TooManyRequestsException: <p>The request throughput limit was exceeded. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#api-requests">Lambda quotas</a>.</p>
            capo_lambda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lambda.types.create_layer_request.CreateLayerRequest]",
        ) -> AsyncOperationResponse[
            "capo_lambda.types.create_layer_response.CreateLayerResponse"
        ]:
            import capo_lambda._operations.aws_gir_api_service.create_layer

            (
                output,
                http_response,
            ) = await capo_lambda._operations.aws_gir_api_service.create_layer.async_create_layer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateLayer")
        )
        input_: capo_lambda.types.create_layer_request.CreateLayerRequest = {
            "layer_name": layer_name
        }
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def read(
        self,
        *,
        layer_name: "capo_lambda.types.layer_name_or_arn.LayerNameOrArn",
        config_overrides: Optional[AsyncLambdaClientConfig] = None,
    ) -> "capo_lambda.types.get_layer_response.GetLayerResponse":
        """<p>Gets information about an <a href="https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html">Lambda layer</a> resource, including its state and description. To get information about a version of the layer, use <a>GetLayerVersion</a>.</p> <p>If the layer name has versions but no layer resource, GetLayer returns <code>ResourceNotFoundException</code>. To get information about those versions, use <a>ListLayerVersions</a> and <a>GetLayerVersion</a>.</p>

        Args:
            layer_name (str): <p>The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.</p>

        Raises:
            capo_lambda.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid.</p>
            capo_lambda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request does not exist.</p>
            capo_lambda.errors.service_exception.ServiceException: <p>The Lambda service encountered an internal error.</p>
            capo_lambda.errors.too_many_requests_exception.TooManyRequestsException: <p>The request throughput limit was exceeded. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#api-requests">Lambda quotas</a>.</p>
            capo_lambda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lambda.types.get_layer_request.GetLayerRequest]",
        ) -> AsyncOperationResponse[
            "capo_lambda.types.get_layer_response.GetLayerResponse"
        ]:
            import capo_lambda._operations.aws_gir_api_service.get_layer

            (
                output,
                http_response,
            ) = await capo_lambda._operations.aws_gir_api_service.get_layer.async_get_layer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetLayer")
        )
        input_: capo_lambda.types.get_layer_request.GetLayerRequest = {
            "layer_name": layer_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update(
        self,
        *,
        layer_name: "capo_lambda.types.layer_name_or_arn.LayerNameOrArn",
        config_overrides: Optional[AsyncLambdaClientConfig] = None,
        description: Optional["capo_lambda.types.description.Description"] = None,
    ) -> "capo_lambda.types.update_layer_response.UpdateLayerResponse":
        """<p>Updates the description of an <a href="https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html">Lambda layer</a> resource. The layer must be in the <code>Active</code> state. To change the layer's tags, use <a>TagResource</a>.</p> <p>The layer's <code>LastUpdateStatus</code> is <code>InProgress</code> until the update finishes. Use <a>GetLayer</a> to check when the <code>LastUpdateStatus</code> is <code>Successful</code>.</p>

        Args:
            layer_name (str): <p>The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.</p>
            description (str, optional): <p>A description of the layer. If you don't specify a description, Lambda keeps the current one. To remove the description, specify an empty string.</p>

        Raises:
            capo_lambda.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid.</p>
            capo_lambda.errors.resource_conflict_exception.ResourceConflictException: <p>The resource already exists, or another operation is in progress.</p>
            capo_lambda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request does not exist.</p>
            capo_lambda.errors.service_exception.ServiceException: <p>The Lambda service encountered an internal error.</p>
            capo_lambda.errors.too_many_requests_exception.TooManyRequestsException: <p>The request throughput limit was exceeded. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#api-requests">Lambda quotas</a>.</p>
            capo_lambda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lambda.types.update_layer_request.UpdateLayerRequest]",
        ) -> AsyncOperationResponse[
            "capo_lambda.types.update_layer_response.UpdateLayerResponse"
        ]:
            import capo_lambda._operations.aws_gir_api_service.update_layer

            (
                output,
                http_response,
            ) = await capo_lambda._operations.aws_gir_api_service.update_layer.async_update_layer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateLayer")
        )
        input_: capo_lambda.types.update_layer_request.UpdateLayerRequest = {
            "layer_name": layer_name
        }
        if description is not None:
            input_["description"] = description

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def delete(
        self,
        *,
        layer_name: "capo_lambda.types.layer_name_or_arn.LayerNameOrArn",
        config_overrides: Optional[AsyncLambdaClientConfig] = None,
    ) -> "capo_lambda.types.delete_layer_response.DeleteLayerResponse":
        """<p>Deletes an <a href="https://docs.aws.amazon.com/lambda/latest/dg/configuration-layers.html">Lambda layer</a> resource and all of its versions. Lambda also deletes the permissions of each version and the tags of the layer.</p> <p>The layer enters the <code>Deleting</code> state and might not be deleted immediately. You can't recover a deleted layer. After you delete a layer, it can take several minutes before you can create a layer with the same name. If the layer name has versions but no layer resource, <code>DeleteLayer</code> returns <code>ResourceNotFoundException</code>.</p>

        Args:
            layer_name (str): <p>The name or Amazon Resource Name (ARN) of the layer. If you specify only the layer name, it is limited to 140 characters in length.</p>

        Raises:
            capo_lambda.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid.</p>
            capo_lambda.errors.resource_conflict_exception.ResourceConflictException: <p>The resource already exists, or another operation is in progress.</p>
            capo_lambda.errors.resource_not_found_exception.ResourceNotFoundException: <p>The resource specified in the request does not exist.</p>
            capo_lambda.errors.service_exception.ServiceException: <p>The Lambda service encountered an internal error.</p>
            capo_lambda.errors.too_many_requests_exception.TooManyRequestsException: <p>The request throughput limit was exceeded. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#api-requests">Lambda quotas</a>.</p>
            capo_lambda.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lambda.types.delete_layer_request.DeleteLayerRequest]",
        ) -> AsyncOperationResponse[
            "capo_lambda.types.delete_layer_response.DeleteLayerResponse"
        ]:
            import capo_lambda._operations.aws_gir_api_service.delete_layer

            (
                output,
                http_response,
            ) = await capo_lambda._operations.aws_gir_api_service.delete_layer.async_delete_layer(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteLayer")
        )
        input_: capo_lambda.types.delete_layer_request.DeleteLayerRequest = {
            "layer_name": layer_name
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list(
        self,
        *,
        config_overrides: Optional[AsyncLambdaClientConfig] = None,
        compatible_architecture: Optional[
            "capo_lambda.types.architecture.Architecture"
        ] = None,
        compatible_runtime: Optional["capo_lambda.types.runtime.Runtime"] = None,
        marker: Optional["capo_lambda.types.string.String"] = None,
        max_items: Optional[
            "capo_lambda.types.max_layer_list_items.MaxLayerListItems"
        ] = None,
        states: Optional[
            "capo_lambda.types.layer_state_filters.LayerStateFilters"
        ] = None,
    ) -> "capo_lambda.types.list_layers_response.ListLayersResponse":
        """<p>Lists <a href="https://docs.aws.amazon.com/lambda/latest/dg/invocation-layers.html">Lambda layers</a> and shows information about the latest version of each. Specify a <a href="https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html">runtime identifier</a> to list only layers that indicate that they're compatible with that runtime. Specify a compatible architecture to include only layers that are compatible with that <a href="https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html">instruction set architecture</a>.</p>

        Args:
            compatible_architecture (capo_lambda.types.architecture.Architecture, optional): <p>The compatible <a href="https://docs.aws.amazon.com/lambda/latest/dg/foundation-arch.html">instruction set architecture</a>.</p>
            compatible_runtime (capo_lambda.types.runtime.Runtime, optional): <p>A runtime identifier.</p> <p>The following list includes deprecated runtimes. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-deprecation-levels">Runtime use after deprecation</a>.</p> <p>For a list of all currently supported runtimes, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported">Supported runtimes</a>.</p>
            marker (str, optional): <p>A pagination token returned by a previous call.</p>
            max_items (int, optional): <p>The maximum number of layers to return.</p>
            states (list[capo_lambda.types.layer_state_filter.LayerStateFilter], optional): <p>Filters the list by layer state. Use <code>None</code> to list only layers that have versions but no layer resource. If you don't specify a state, the list includes every layer, including layers that have versions but no layer resource.</p>

        Raises:
            capo_lambda.errors.invalid_parameter_value_exception.InvalidParameterValueException: <p>One of the parameters in the request is not valid.</p>
            capo_lambda.errors.service_exception.ServiceException: <p>The Lambda service encountered an internal error.</p>
            capo_lambda.errors.too_many_requests_exception.TooManyRequestsException: <p>The request throughput limit was exceeded. For more information, see <a href="https://docs.aws.amazon.com/lambda/latest/dg/gettingstarted-limits.html#api-requests">Lambda quotas</a>.</p>
            capo_lambda.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list the layers that are compatible with your function's runtime
            The following example returns information about layers that are compatible with the Python 3.7 runtime.

            >>> await client.list(compatible_runtime='python3.7')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_lambda.types.list_layers_request.ListLayersRequest]",
        ) -> AsyncOperationResponse[
            "capo_lambda.types.list_layers_response.ListLayersResponse"
        ]:
            import capo_lambda._operations.aws_gir_api_service.list_layers

            (
                output,
                http_response,
            ) = await capo_lambda._operations.aws_gir_api_service.list_layers.async_list_layers(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListLayers")
        )
        input_: capo_lambda.types.list_layers_request.ListLayersRequest = {}
        if compatible_architecture is not None:
            input_["compatible_architecture"] = compatible_architecture
        if compatible_runtime is not None:
            input_["compatible_runtime"] = compatible_runtime
        if marker is not None:
            input_["marker"] = marker
        if max_items is not None:
            input_["max_items"] = max_items
        if states is not None:
            input_["states"] = states

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

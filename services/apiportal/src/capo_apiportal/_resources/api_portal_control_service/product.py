from __future__ import annotations

from typing import TYPE_CHECKING, Optional

import capo_apiportal._auth._signers
import capo_apiportal._auth._sigv4
from capo_apiportal._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_apiportal.types.account_id
    import capo_apiportal.types.api_selection_configuration
    import capo_apiportal.types.associate_managed_apis_request
    import capo_apiportal.types.associate_managed_apis_response
    import capo_apiportal.types.create_product_request
    import capo_apiportal.types.create_product_response
    import capo_apiportal.types.delete_product_request
    import capo_apiportal.types.disassociate_managed_apis_request
    import capo_apiportal.types.disassociate_managed_apis_response
    import capo_apiportal.types.display_order
    import capo_apiportal.types.get_product_request
    import capo_apiportal.types.get_product_response
    import capo_apiportal.types.list_products_request
    import capo_apiportal.types.list_products_response
    import capo_apiportal.types.managed_api_id
    import capo_apiportal.types.managed_api_id_list
    import capo_apiportal.types.max_results
    import capo_apiportal.types.next_token
    import capo_apiportal.types.product_description
    import capo_apiportal.types.product_id
    import capo_apiportal.types.product_name
    import capo_apiportal.types.product_summary
    import capo_apiportal.types.resource_owner
    import capo_apiportal.types.tags
    import capo_apiportal.types.update_product_request
    import capo_apiportal.types.update_product_response
    from capo_apiportal._services.api_portal import (
        APIPortalClient,
        APIPortalClientConfig,
    )
    from capo_apiportal._services.async_api_portal import (
        AsyncAPIPortalClient,
        AsyncAPIPortalClientConfig,
    )


class Product:
    def __init__(self, service: APIPortalClient) -> None:
        self._service = service

    def create(
        self,
        *,
        display_name: "capo_apiportal.types.product_name.ProductName",
        config_overrides: Optional[APIPortalClientConfig] = None,
        description: Optional[
            "capo_apiportal.types.product_description.ProductDescription"
        ] = None,
        tags: Optional["capo_apiportal.types.tags.Tags"] = None,
        api_selection_configuration: Optional[
            "capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration"
        ] = None,
    ) -> "capo_apiportal.types.create_product_response.CreateProductResponse":
        """Creates a product. A product groups Managed APIs with their API pages and product pages so a portal can publish them together.

        Args:
            display_name (str): The name of the product, from 1 to 255 characters.
            description (str, optional): A description of the product, up to 1024 characters.
            api_selection_configuration (capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration, optional): How Managed APIs are selected for the product. The selection mode can't be changed after the product is created.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.create_product_request.CreateProductRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.create_product_response.CreateProductResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.create_product

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.create_product.create_product(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateProduct")
        )
        input_: capo_apiportal.types.create_product_request.CreateProductRequest = {
            "display_name": display_name
        }
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags
        if api_selection_configuration is not None:
            input_["api_selection_configuration"] = api_selection_configuration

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
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[APIPortalClientConfig] = None,
        resource_owner_account_id: Optional[
            "capo_apiportal.types.account_id.AccountId"
        ] = None,
    ) -> "capo_apiportal.types.get_product_response.GetProductResponse":
        """Returns a product. To read a product shared with you by another account, supply `resourceOwnerAccountId`.

        Args:
            product_id (str): The identifier of the product.
            resource_owner_account_id (str, optional): The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.get_product_request.GetProductRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.get_product_response.GetProductResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_product

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.get_product.get_product(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetProduct")
        )
        input_: capo_apiportal.types.get_product_request.GetProductRequest = {
            "product_id": product_id
        }
        if resource_owner_account_id is not None:
            input_["resource_owner_account_id"] = resource_owner_account_id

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
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[APIPortalClientConfig] = None,
        display_name: Optional["capo_apiportal.types.product_name.ProductName"] = None,
        description: Optional[
            "capo_apiportal.types.product_description.ProductDescription"
        ] = None,
        display_order: Optional[
            "capo_apiportal.types.display_order.DisplayOrder"
        ] = None,
        api_selection_configuration: Optional[
            "capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration"
        ] = None,
    ) -> "capo_apiportal.types.update_product_response.UpdateProductResponse":
        """Updates a product. Only the fields supplied in the request are changed.

        Args:
            product_id (str): The identifier of the product.
            display_name (str, optional): The new name of the product. Omit it to keep the current name.
            description (str, optional): The new description of the product. Omit it to keep the current description.
            display_order (capo_apiportal.types.display_order.DisplayOrder, optional): The new page order. Omit it to keep the current order.
            api_selection_configuration (capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration, optional): The new API selection settings. The selection mode must match the mode the product was created with. Omit it to keep the current settings.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.update_product_request.UpdateProductRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.update_product_response.UpdateProductResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.update_product

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.update_product.update_product(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateProduct")
        )
        input_: capo_apiportal.types.update_product_request.UpdateProductRequest = {
            "product_id": product_id
        }
        if display_name is not None:
            input_["display_name"] = display_name
        if description is not None:
            input_["description"] = description
        if display_order is not None:
            input_["display_order"] = display_order
        if api_selection_configuration is not None:
            input_["api_selection_configuration"] = api_selection_configuration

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
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[APIPortalClientConfig] = None,
    ) -> None:
        """Deletes a product.

        Args:
            product_id (str): The identifier of the product.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.delete_product_request.DeleteProductRequest]",
        ) -> OperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.delete_product

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.delete_product.delete_product(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteProduct")
        )
        input_: capo_apiportal.types.delete_product_request.DeleteProductRequest = {
            "product_id": product_id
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
        config_overrides: Optional[APIPortalClientConfig] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
        resource_owner: Optional[
            "capo_apiportal.types.resource_owner.ResourceOwner"
        ] = None,
        managed_api_id: Optional[
            "capo_apiportal.types.managed_api_id.ManagedApiId"
        ] = None,
    ) -> "capo_apiportal.types.list_products_response.ListProductsResponse":
        """Lists products you own, products shared with you, or both.

        Args:
            max_results (int, optional): The maximum number of results to return in one page, from 1 to 100.
            next_token (str, optional): The pagination token returned by a previous call. Omit it to get the first page.
            resource_owner (capo_apiportal.types.resource_owner.ResourceOwner, optional): Whose products to return: `SELF` for your own, `OTHER_ACCOUNTS` for products shared with you, or `ALL`. Defaults to `ALL`, or to `SELF` when `managedApiId` is supplied.
            managed_api_id (str, optional): Optional filter: when supplied, only Products this Managed API is associated with are returned.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.list_products_request.ListProductsRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.list_products_response.ListProductsResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.list_products

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.list_products.list_products(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListProducts")
        )
        input_: capo_apiportal.types.list_products_request.ListProductsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if resource_owner is not None:
            input_["resource_owner"] = resource_owner
        if managed_api_id is not None:
            input_["managed_api_id"] = managed_api_id

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def associate_managed_apis(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        managed_api_ids: "capo_apiportal.types.managed_api_id_list.ManagedApiIdList",
        config_overrides: Optional[APIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.associate_managed_apis_response.AssociateManagedApisResponse":
        """Associate one or more Managed APIs with a product. Best-effort — IDs that fail are returned in {@link AssociateManagedApisResponse#failedItems}; IDs that succeed are omitted. Associating an already-associated Managed API is a no-op (not reported as failure).

        Args:
            product_id (str): The identifier of the product to associate the Managed APIs with.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.associate_managed_apis_request.AssociateManagedApisRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.associate_managed_apis_response.AssociateManagedApisResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.associate_managed_apis

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.associate_managed_apis.associate_managed_apis(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("AssociateManagedApis")
        )
        input_: capo_apiportal.types.associate_managed_apis_request.AssociateManagedApisRequest = {
            "product_id": product_id,
            "managed_api_ids": managed_api_ids,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def disassociate_managed_apis(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        managed_api_ids: "capo_apiportal.types.managed_api_id_list.ManagedApiIdList",
        config_overrides: Optional[APIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.disassociate_managed_apis_response.DisassociateManagedApisResponse":
        """Disassociate one or more Managed APIs from a product. Best-effort — IDs that fail are returned in {@link DisassociateManagedApisResponse#failedItems}; IDs that succeed are omitted. Disassociating an unmapped Managed API is a no-op (not reported as failure).

        Args:
            product_id (str): The identifier of the product to disassociate the Managed APIs from.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        def _handler(
            req: "OperationRequest[capo_apiportal.types.disassociate_managed_apis_request.DisassociateManagedApisRequest]",
        ) -> OperationResponse[
            "capo_apiportal.types.disassociate_managed_apis_response.DisassociateManagedApisResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.disassociate_managed_apis

            output, http_response = (
                capo_apiportal._operations.api_portal_control_service.disassociate_managed_apis.disassociate_managed_apis(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DisassociateManagedApis")
        )
        input_: capo_apiportal.types.disassociate_managed_apis_request.DisassociateManagedApisRequest = {
            "product_id": product_id,
            "managed_api_ids": managed_api_ids,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncProduct:
    def __init__(self, service: AsyncAPIPortalClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        display_name: "capo_apiportal.types.product_name.ProductName",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        description: Optional[
            "capo_apiportal.types.product_description.ProductDescription"
        ] = None,
        tags: Optional["capo_apiportal.types.tags.Tags"] = None,
        api_selection_configuration: Optional[
            "capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration"
        ] = None,
    ) -> "capo_apiportal.types.create_product_response.CreateProductResponse":
        """Creates a product. A product groups Managed APIs with their API pages and product pages so a portal can publish them together.

        Args:
            display_name (str): The name of the product, from 1 to 255 characters.
            description (str, optional): A description of the product, up to 1024 characters.
            api_selection_configuration (capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration, optional): How Managed APIs are selected for the product. The selection mode can't be changed after the product is created.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.create_product_request.CreateProductRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.create_product_response.CreateProductResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.create_product

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.create_product.async_create_product(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("CreateProduct")
        )
        input_: capo_apiportal.types.create_product_request.CreateProductRequest = {
            "display_name": display_name
        }
        if description is not None:
            input_["description"] = description
        if tags is not None:
            input_["tags"] = tags
        if api_selection_configuration is not None:
            input_["api_selection_configuration"] = api_selection_configuration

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
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        resource_owner_account_id: Optional[
            "capo_apiportal.types.account_id.AccountId"
        ] = None,
    ) -> "capo_apiportal.types.get_product_response.GetProductResponse":
        """Returns a product. To read a product shared with you by another account, supply `resourceOwnerAccountId`.

        Args:
            product_id (str): The identifier of the product.
            resource_owner_account_id (str, optional): The AWS account ID that owns the product. Supply it to read a product shared with you by another account. Omit it for products in your own account.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.get_product_request.GetProductRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.get_product_response.GetProductResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.get_product

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.get_product.async_get_product(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetProduct")
        )
        input_: capo_apiportal.types.get_product_request.GetProductRequest = {
            "product_id": product_id
        }
        if resource_owner_account_id is not None:
            input_["resource_owner_account_id"] = resource_owner_account_id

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
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        display_name: Optional["capo_apiportal.types.product_name.ProductName"] = None,
        description: Optional[
            "capo_apiportal.types.product_description.ProductDescription"
        ] = None,
        display_order: Optional[
            "capo_apiportal.types.display_order.DisplayOrder"
        ] = None,
        api_selection_configuration: Optional[
            "capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration"
        ] = None,
    ) -> "capo_apiportal.types.update_product_response.UpdateProductResponse":
        """Updates a product. Only the fields supplied in the request are changed.

        Args:
            product_id (str): The identifier of the product.
            display_name (str, optional): The new name of the product. Omit it to keep the current name.
            description (str, optional): The new description of the product. Omit it to keep the current description.
            display_order (capo_apiportal.types.display_order.DisplayOrder, optional): The new page order. Omit it to keep the current order.
            api_selection_configuration (capo_apiportal.types.api_selection_configuration.ApiSelectionConfiguration, optional): The new API selection settings. The selection mode must match the mode the product was created with. Omit it to keep the current settings.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.update_product_request.UpdateProductRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.update_product_response.UpdateProductResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.update_product

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.update_product.async_update_product(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateProduct")
        )
        input_: capo_apiportal.types.update_product_request.UpdateProductRequest = {
            "product_id": product_id
        }
        if display_name is not None:
            input_["display_name"] = display_name
        if description is not None:
            input_["description"] = description
        if display_order is not None:
            input_["display_order"] = display_order
        if api_selection_configuration is not None:
            input_["api_selection_configuration"] = api_selection_configuration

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
        product_id: "capo_apiportal.types.product_id.ProductId",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> None:
        """Deletes a product.

        Args:
            product_id (str): The identifier of the product.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.delete_product_request.DeleteProductRequest]",
        ) -> AsyncOperationResponse[None]:
            import capo_apiportal._operations.api_portal_control_service.delete_product

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.delete_product.async_delete_product(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteProduct")
        )
        input_: capo_apiportal.types.delete_product_request.DeleteProductRequest = {
            "product_id": product_id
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
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
        max_results: Optional["capo_apiportal.types.max_results.MaxResults"] = None,
        next_token: Optional["capo_apiportal.types.next_token.NextToken"] = None,
        resource_owner: Optional[
            "capo_apiportal.types.resource_owner.ResourceOwner"
        ] = None,
        managed_api_id: Optional[
            "capo_apiportal.types.managed_api_id.ManagedApiId"
        ] = None,
    ) -> "capo_apiportal.types.list_products_response.ListProductsResponse":
        """Lists products you own, products shared with you, or both.

        Args:
            max_results (int, optional): The maximum number of results to return in one page, from 1 to 100.
            next_token (str, optional): The pagination token returned by a previous call. Omit it to get the first page.
            resource_owner (capo_apiportal.types.resource_owner.ResourceOwner, optional): Whose products to return: `SELF` for your own, `OTHER_ACCOUNTS` for products shared with you, or `ALL`. Defaults to `ALL`, or to `SELF` when `managedApiId` is supplied.
            managed_api_id (str, optional): Optional filter: when supplied, only Products this Managed API is associated with are returned.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.list_products_request.ListProductsRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.list_products_response.ListProductsResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.list_products

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.list_products.async_list_products(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListProducts")
        )
        input_: capo_apiportal.types.list_products_request.ListProductsRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token
        if resource_owner is not None:
            input_["resource_owner"] = resource_owner
        if managed_api_id is not None:
            input_["managed_api_id"] = managed_api_id

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def associate_managed_apis(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        managed_api_ids: "capo_apiportal.types.managed_api_id_list.ManagedApiIdList",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.associate_managed_apis_response.AssociateManagedApisResponse":
        """Associate one or more Managed APIs with a product. Best-effort — IDs that fail are returned in {@link AssociateManagedApisResponse#failedItems}; IDs that succeed are omitted. Associating an already-associated Managed API is a no-op (not reported as failure).

        Args:
            product_id (str): The identifier of the product to associate the Managed APIs with.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.associate_managed_apis_request.AssociateManagedApisRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.associate_managed_apis_response.AssociateManagedApisResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.associate_managed_apis

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.associate_managed_apis.async_associate_managed_apis(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("AssociateManagedApis")
        )
        input_: capo_apiportal.types.associate_managed_apis_request.AssociateManagedApisRequest = {
            "product_id": product_id,
            "managed_api_ids": managed_api_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_managed_apis(
        self,
        *,
        product_id: "capo_apiportal.types.product_id.ProductId",
        managed_api_ids: "capo_apiportal.types.managed_api_id_list.ManagedApiIdList",
        config_overrides: Optional[AsyncAPIPortalClientConfig] = None,
    ) -> "capo_apiportal.types.disassociate_managed_apis_response.DisassociateManagedApisResponse":
        """Disassociate one or more Managed APIs from a product. Best-effort — IDs that fail are returned in {@link DisassociateManagedApisResponse#failedItems}; IDs that succeed are omitted. Disassociating an unmapped Managed API is a no-op (not reported as failure).

        Args:
            product_id (str): The identifier of the product to disassociate the Managed APIs from.

        Raises:
            capo_apiportal.errors.access_denied_exception.AccessDeniedException: You do not have permission to perform this operation.
            capo_apiportal.errors.bad_request_exception.BadRequestException: The request is not valid. The message identifies the field or value that failed validation.
            capo_apiportal.errors.limit_exceeded_exception.LimitExceededException: The request rate or a service quota was exceeded. Reduce the request rate or the number of resources and try again.
            capo_apiportal.errors.resource_not_found_exception.ResourceNotFoundException: The requested resource does not exist, or you do not have access to it.
            capo_apiportal.errors.UnknownServiceError: The service returned an error code this client does not model.
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_apiportal.types.disassociate_managed_apis_request.DisassociateManagedApisRequest]",
        ) -> AsyncOperationResponse[
            "capo_apiportal.types.disassociate_managed_apis_response.DisassociateManagedApisResponse"
        ]:
            import capo_apiportal._operations.api_portal_control_service.disassociate_managed_apis

            (
                output,
                http_response,
            ) = await capo_apiportal._operations.api_portal_control_service.disassociate_managed_apis.async_disassociate_managed_apis(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DisassociateManagedApis")
        )
        input_: capo_apiportal.types.disassociate_managed_apis_request.DisassociateManagedApisRequest = {
            "product_id": product_id,
            "managed_api_ids": managed_api_ids,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

from __future__ import annotations

import uuid
from typing import TYPE_CHECKING, Any, Optional

from capo_elb_proxy._services._pipeline import (
    AsyncOperationRequest,
    AsyncOperationResponse,
    OperationLogging,
    OperationRequest,
    OperationResponse,
    aexecute_pipeline,
    execute_pipeline,
)

if TYPE_CHECKING:
    import capo_elb_proxy.types.associate_certificate_request
    import capo_elb_proxy.types.associate_certificate_response
    import capo_elb_proxy.types.certificate_association
    import capo_elb_proxy.types.certificate_identifier
    import capo_elb_proxy.types.client_token
    import capo_elb_proxy.types.configuration_archive
    import capo_elb_proxy.types.configuration_file
    import capo_elb_proxy.types.create_proxy_request
    import capo_elb_proxy.types.create_proxy_response
    import capo_elb_proxy.types.customer_kms_key_arn
    import capo_elb_proxy.types.delete_proxy_request
    import capo_elb_proxy.types.delete_proxy_response
    import capo_elb_proxy.types.disassociate_certificate_request
    import capo_elb_proxy.types.disassociate_certificate_response
    import capo_elb_proxy.types.get_proxy_attributes_request
    import capo_elb_proxy.types.get_proxy_attributes_response
    import capo_elb_proxy.types.get_proxy_configuration_contents_request
    import capo_elb_proxy.types.get_proxy_configuration_contents_response
    import capo_elb_proxy.types.get_proxy_request
    import capo_elb_proxy.types.get_proxy_response
    import capo_elb_proxy.types.get_proxy_update_request
    import capo_elb_proxy.types.get_proxy_update_response
    import capo_elb_proxy.types.iam_role_arn
    import capo_elb_proxy.types.list_certificate_associations_request
    import capo_elb_proxy.types.list_certificate_associations_response
    import capo_elb_proxy.types.list_proxies_request
    import capo_elb_proxy.types.list_proxies_response
    import capo_elb_proxy.types.list_proxy_updates_request
    import capo_elb_proxy.types.list_proxy_updates_response
    import capo_elb_proxy.types.next_token
    import capo_elb_proxy.types.proxy_attribute_list
    import capo_elb_proxy.types.proxy_configuration
    import capo_elb_proxy.types.proxy_identifier
    import capo_elb_proxy.types.proxy_name
    import capo_elb_proxy.types.proxy_network_user_configuration
    import capo_elb_proxy.types.proxy_summary
    import capo_elb_proxy.types.proxy_type
    import capo_elb_proxy.types.proxy_update_identifier
    import capo_elb_proxy.types.proxy_update_summary
    import capo_elb_proxy.types.proxy_version
    import capo_elb_proxy.types.tag_map
    import capo_elb_proxy.types.update_proxy_attributes_request
    import capo_elb_proxy.types.update_proxy_attributes_response
    import capo_elb_proxy.types.update_proxy_configuration_request
    import capo_elb_proxy.types.update_proxy_configuration_response
    import capo_elb_proxy.types.update_proxy_network_configuration_request
    import capo_elb_proxy.types.update_proxy_network_configuration_response
    import capo_elb_proxy.types.update_proxy_vpc_configuration
    from capo_elb_proxy._services.async_elb_proxy import (
        AsyncELBProxyClient,
        AsyncELBProxyClientConfig,
    )
    from capo_elb_proxy._services.elb_proxy import ELBProxyClient, ELBProxyClientConfig


class Proxy:
    def __init__(self, service: ELBProxyClient) -> None:
        self._service = service

    def create(
        self,
        *,
        name: "capo_elb_proxy.types.proxy_name.ProxyName",
        type: "capo_elb_proxy.types.proxy_type.ProxyType",
        proxy_version: "capo_elb_proxy.types.proxy_version.ProxyVersion",
        role_arn: "capo_elb_proxy.types.iam_role_arn.IamRoleArn",
        configuration: "capo_elb_proxy.types.proxy_configuration.ProxyConfiguration",
        network_configuration: "capo_elb_proxy.types.proxy_network_user_configuration.ProxyNetworkUserConfiguration",
        config_overrides: Optional[ELBProxyClientConfig] = None,
        attributes: Optional[
            "capo_elb_proxy.types.proxy_attribute_list.ProxyAttributeList"
        ] = None,
        customer_kms_key_arn: Optional[
            "capo_elb_proxy.types.customer_kms_key_arn.CustomerKmsKeyArn"
        ] = None,
        tags: Optional["capo_elb_proxy.types.tag_map.TagMap"] = None,
        client_token: Optional["capo_elb_proxy.types.client_token.ClientToken"] = None,
    ) -> "capo_elb_proxy.types.create_proxy_response.CreateProxyResponse":
        """Creates a proxy. A proxy is a fully managed, Envoy-based proxy that runs your Envoy configuration on Amazon EC2 instances inside your own virtual private cloud (VPC). AWS provisions and scales the proxy, upgrades the Envoy version, patches the operating system, and monitors its health.

        Args:
            name (str): The name of the proxy. The name must be unique within your account for the Region. The valid characters are a-z, 0-9, and hyphens (-). You can't use a hyphen as the first or last character.
            type (capo_elb_proxy.types.proxy_type.ProxyType): The type of proxy.
            proxy_version (str): The version of the proxy software, in `major.minor` format.
            role_arn (str): The Amazon Resource Name (ARN) of the IAM role that provides permissions to the code that your Envoy configuration runs on the proxy, such as filters and extensions. These are the permissions that this code needs when it calls AWS services.
            configuration (capo_elb_proxy.types.proxy_configuration.ProxyConfiguration): The configuration for the proxy.
            network_configuration (capo_elb_proxy.types.proxy_network_user_configuration.ProxyNetworkUserConfiguration): The network configuration for the proxy.
            attributes (list[capo_elb_proxy.types.attribute.Attribute], optional): The attributes for the proxy. Attributes can be changed after creation. Attributes that you don't specify are set to their default values.
            customer_kms_key_arn (str, optional): The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content. If you don't specify a key, the default service-owned key is used.
            tags (dict[str, str], optional): The tags for the proxy.
            client_token (str, optional): A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_elb_proxy.errors.operation_not_permitted_exception.OperationNotPermittedException: The requested operation is not permitted.
            capo_elb_proxy.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To create a proxy
            The following example creates a proxy with the specified name, Envoy version, IAM role, and configuration file. The proxy is internet-facing over IPv4, runs in the specified subnets with the specified security group, and has deletion protection enabled.

            >>> client.create(name='my-proxy', type='envoy', proxy_version='1.40', role_arn='arn:aws:iam::123456789012:role/my-proxy-role', configuration={'configurationFile': {'configurationBytes': 'c3RhdGljX3Jlc291cmNlczoge30K'}}, network_configuration={'ipConfiguration': {'ipAddressingConfiguration': {'ipv4Addressability': 'internet-facing', 'ipv6Addressability': 'off'}}, 'vpcConfiguration': {'subnets': [{'subnetId': 'subnet-8360a9e7'}, {'subnetId': 'subnet-b7d581c0'}], 'securityGroups': [{'securityGroupId': 'sg-903004f8'}]}}, attributes=[{'key': 'deletion_protection.enabled', 'value': 'true'}], tags={'Environment': 'production'})
        """

        def _handler(
            req: "OperationRequest[capo_elb_proxy.types.create_proxy_request.CreateProxyRequest]",
        ) -> OperationResponse[
            "capo_elb_proxy.types.create_proxy_response.CreateProxyResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.create_proxy

            output, http_response = (
                capo_elb_proxy._operations.elb_proxy.create_proxy.create_proxy(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_elb_proxy.types.create_proxy_request.CreateProxyRequest",
        ) -> dict[str, Any]:
            import capo_elb_proxy.types.create_proxy_request

            return capo_elb_proxy.types.create_proxy_request._redact_sensitive(input_)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreateProxy", redact_input=_redact_input),
        )
        input_: capo_elb_proxy.types.create_proxy_request.CreateProxyRequest = {
            "name": name,
            "type": type,
            "proxy_version": proxy_version,
            "role_arn": role_arn,
            "configuration": configuration,
            "network_configuration": network_configuration,
        }
        if attributes is not None:
            input_["attributes"] = attributes
        if customer_kms_key_arn is not None:
            input_["customer_kms_key_arn"] = customer_kms_key_arn
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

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
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[ELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.get_proxy_response.GetProxyResponse":
        """Retrieves information about the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about a proxy
            The following example gets information about the specified proxy.

            >>> client.read(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        def _handler(
            req: "OperationRequest[capo_elb_proxy.types.get_proxy_request.GetProxyRequest]",
        ) -> OperationResponse[
            "capo_elb_proxy.types.get_proxy_response.GetProxyResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.get_proxy

            output, http_response = (
                capo_elb_proxy._operations.elb_proxy.get_proxy.get_proxy(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetProxy")
        )
        input_: capo_elb_proxy.types.get_proxy_request.GetProxyRequest = {
            "proxy_identifier": proxy_identifier
        }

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
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[ELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.delete_proxy_response.DeleteProxyResponse":
        """Deletes a proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.operation_not_permitted_exception.OperationNotPermittedException: The requested operation is not permitted.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To delete a proxy
            The following example deletes the specified proxy. You must turn off deletion protection before you can delete a proxy.

            >>> client.delete(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        def _handler(
            req: "OperationRequest[capo_elb_proxy.types.delete_proxy_request.DeleteProxyRequest]",
        ) -> OperationResponse[
            "capo_elb_proxy.types.delete_proxy_response.DeleteProxyResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.delete_proxy

            output, http_response = (
                capo_elb_proxy._operations.elb_proxy.delete_proxy.delete_proxy(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteProxy")
        )
        input_: capo_elb_proxy.types.delete_proxy_request.DeleteProxyRequest = {
            "proxy_identifier": proxy_identifier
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
        config_overrides: Optional[ELBProxyClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_elb_proxy.types.next_token.NextToken"] = None,
    ) -> "capo_elb_proxy.types.list_proxies_response.ListProxiesResponse":
        """Lists the proxies owned by the caller account.

        Args:
            max_results (int, optional): The maximum number of results to return.
            next_token (str, optional): A pagination token for the next page of results.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list your proxies
            The following example lists the proxies owned by the calling account.

            >>> client.list()
        """

        def _handler(
            req: "OperationRequest[capo_elb_proxy.types.list_proxies_request.ListProxiesRequest]",
        ) -> OperationResponse[
            "capo_elb_proxy.types.list_proxies_response.ListProxiesResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.list_proxies

            output, http_response = (
                capo_elb_proxy._operations.elb_proxy.list_proxies.list_proxies(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListProxies")
        )
        input_: capo_elb_proxy.types.list_proxies_request.ListProxiesRequest = {}
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def associate_certificate(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        certificate_identifier: "capo_elb_proxy.types.certificate_identifier.CertificateIdentifier",
        config_overrides: Optional[ELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.associate_certificate_response.AssociateCertificateResponse":
        """Associates an ACM certificate with the specified Proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            certificate_identifier (str): The Amazon Resource Name (ARN) of the ACM certificate.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To associate a certificate with a proxy
            The following example associates the specified ACM certificate with the specified proxy.

            >>> client.associate_certificate(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', certificate_identifier='arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012')
        """

        def _handler(
            req: "OperationRequest[capo_elb_proxy.types.associate_certificate_request.AssociateCertificateRequest]",
        ) -> OperationResponse[
            "capo_elb_proxy.types.associate_certificate_response.AssociateCertificateResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.associate_certificate

            output, http_response = (
                capo_elb_proxy._operations.elb_proxy.associate_certificate.associate_certificate(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("AssociateCertificate")
        )
        input_: capo_elb_proxy.types.associate_certificate_request.AssociateCertificateRequest = {
            "proxy_identifier": proxy_identifier,
            "certificate_identifier": certificate_identifier,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def disassociate_certificate(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        certificate_identifier: "capo_elb_proxy.types.certificate_identifier.CertificateIdentifier",
        config_overrides: Optional[ELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.disassociate_certificate_response.DisassociateCertificateResponse":
        """Disassociates an ACM certificate from the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            certificate_identifier (str): The Amazon Resource Name (ARN) of the ACM certificate.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To disassociate a certificate from a proxy
            The following example disassociates the specified ACM certificate from the specified proxy.

            >>> client.disassociate_certificate(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', certificate_identifier='arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012')
        """

        def _handler(
            req: "OperationRequest[capo_elb_proxy.types.disassociate_certificate_request.DisassociateCertificateRequest]",
        ) -> OperationResponse[
            "capo_elb_proxy.types.disassociate_certificate_response.DisassociateCertificateResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.disassociate_certificate

            output, http_response = (
                capo_elb_proxy._operations.elb_proxy.disassociate_certificate.disassociate_certificate(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DisassociateCertificate")
        )
        input_: capo_elb_proxy.types.disassociate_certificate_request.DisassociateCertificateRequest = {
            "proxy_identifier": proxy_identifier,
            "certificate_identifier": certificate_identifier,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_proxy_attributes(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[ELBProxyClientConfig] = None,
    ) -> (
        "capo_elb_proxy.types.get_proxy_attributes_response.GetProxyAttributesResponse"
    ):
        """Retrieves the attributes for the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get the attributes for a proxy
            The following example gets the attributes for the specified proxy. The output includes the default value of each attribute that you can update.

            >>> client.get_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        def _handler(
            req: "OperationRequest[capo_elb_proxy.types.get_proxy_attributes_request.GetProxyAttributesRequest]",
        ) -> OperationResponse[
            "capo_elb_proxy.types.get_proxy_attributes_response.GetProxyAttributesResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.get_proxy_attributes

            output, http_response = (
                capo_elb_proxy._operations.elb_proxy.get_proxy_attributes.get_proxy_attributes(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetProxyAttributes")
        )
        input_: capo_elb_proxy.types.get_proxy_attributes_request.GetProxyAttributesRequest = {
            "proxy_identifier": proxy_identifier
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_proxy_configuration_contents(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[ELBProxyClientConfig] = None,
        include_config_file: Optional[bool] = None,
        include_config_archive: Optional[bool] = None,
    ) -> "capo_elb_proxy.types.get_proxy_configuration_contents_response.GetProxyConfigurationContentsResponse":
        """Retrieves the configuration file, the configuration archive, or both for the specified proxy. This operation is separate from GetProxy so that you can grant access to proxy metadata without granting access to the configuration content.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            include_config_file (bool, optional): Indicates whether to include the configuration file contents in the response. The default is `false`.
            include_config_archive (bool, optional): Indicates whether to include the configuration archive contents in the response. The default is `false`.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get the configuration for a proxy
            The following example gets the configuration file for the specified proxy. The configuration archive isn't included.

            >>> client.get_proxy_configuration_contents(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', include_config_file=True, include_config_archive=False)
        """

        def _handler(
            req: "OperationRequest[capo_elb_proxy.types.get_proxy_configuration_contents_request.GetProxyConfigurationContentsRequest]",
        ) -> OperationResponse[
            "capo_elb_proxy.types.get_proxy_configuration_contents_response.GetProxyConfigurationContentsResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.get_proxy_configuration_contents

            output, http_response = (
                capo_elb_proxy._operations.elb_proxy.get_proxy_configuration_contents.get_proxy_configuration_contents(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_elb_proxy.types.get_proxy_configuration_contents_response.GetProxyConfigurationContentsResponse",
        ) -> dict[str, Any]:
            import capo_elb_proxy.types.get_proxy_configuration_contents_response

            return capo_elb_proxy.types.get_proxy_configuration_contents_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "GetProxyConfigurationContents", redact_output=_redact_output
            ),
        )
        input_: capo_elb_proxy.types.get_proxy_configuration_contents_request.GetProxyConfigurationContentsRequest = {
            "proxy_identifier": proxy_identifier
        }
        if include_config_file is not None:
            input_["include_config_file"] = include_config_file
        if include_config_archive is not None:
            input_["include_config_archive"] = include_config_archive

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def get_proxy_update(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        update_identifier: "capo_elb_proxy.types.proxy_update_identifier.ProxyUpdateIdentifier",
        config_overrides: Optional[ELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.get_proxy_update_response.GetProxyUpdateResponse":
        """Retrieves information about the specified proxy update.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            update_identifier (str): The ID of the update.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about a proxy update
            The following example gets information about the specified update for the specified proxy. The configuration is valid and was applied to all proxy nodes.

            >>> client.get_proxy_update(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', update_identifier='a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
        """

        def _handler(
            req: "OperationRequest[capo_elb_proxy.types.get_proxy_update_request.GetProxyUpdateRequest]",
        ) -> OperationResponse[
            "capo_elb_proxy.types.get_proxy_update_response.GetProxyUpdateResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.get_proxy_update

            output, http_response = (
                capo_elb_proxy._operations.elb_proxy.get_proxy_update.get_proxy_update(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetProxyUpdate")
        )
        input_: capo_elb_proxy.types.get_proxy_update_request.GetProxyUpdateRequest = {
            "proxy_identifier": proxy_identifier,
            "update_identifier": update_identifier,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_certificate_associations(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[ELBProxyClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_elb_proxy.types.next_token.NextToken"] = None,
    ) -> "capo_elb_proxy.types.list_certificate_associations_response.ListCertificateAssociationsResponse":
        """Lists the ACM certificate associations for the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            max_results (int, optional): The maximum number of results to return.
            next_token (str, optional): A pagination token for the next page of results.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list the certificate associations for a proxy
            The following example lists the ACM certificates associated with the specified proxy.

            >>> client.list_certificate_associations(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        def _handler(
            req: "OperationRequest[capo_elb_proxy.types.list_certificate_associations_request.ListCertificateAssociationsRequest]",
        ) -> OperationResponse[
            "capo_elb_proxy.types.list_certificate_associations_response.ListCertificateAssociationsResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.list_certificate_associations

            output, http_response = (
                capo_elb_proxy._operations.elb_proxy.list_certificate_associations.list_certificate_associations(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListCertificateAssociations")
        )
        input_: capo_elb_proxy.types.list_certificate_associations_request.ListCertificateAssociationsRequest = {
            "proxy_identifier": proxy_identifier
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def list_proxy_updates(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[ELBProxyClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_elb_proxy.types.next_token.NextToken"] = None,
    ) -> "capo_elb_proxy.types.list_proxy_updates_response.ListProxyUpdatesResponse":
        """Lists the updates for the specified proxy, most recently submitted first.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            max_results (int, optional): The maximum number of results to return.
            next_token (str, optional): A pagination token for the next page of results.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list the updates for a proxy
            The following example lists the updates for the specified proxy.

            >>> client.list_proxy_updates(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        def _handler(
            req: "OperationRequest[capo_elb_proxy.types.list_proxy_updates_request.ListProxyUpdatesRequest]",
        ) -> OperationResponse[
            "capo_elb_proxy.types.list_proxy_updates_response.ListProxyUpdatesResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.list_proxy_updates

            output, http_response = (
                capo_elb_proxy._operations.elb_proxy.list_proxy_updates.list_proxy_updates(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListProxyUpdates")
        )
        input_: capo_elb_proxy.types.list_proxy_updates_request.ListProxyUpdatesRequest = {
            "proxy_identifier": proxy_identifier
        }
        if max_results is not None:
            input_["max_results"] = max_results
        if next_token is not None:
            input_["next_token"] = next_token

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_proxy_attributes(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        attributes: "capo_elb_proxy.types.proxy_attribute_list.ProxyAttributeList",
        config_overrides: Optional[ELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.update_proxy_attributes_response.UpdateProxyAttributesResponse":
        """Updates the attributes for the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            attributes (list[capo_elb_proxy.types.attribute.Attribute]): The attributes to update. Attributes that you don't specify are unchanged.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To enable deletion protection
            The following example enables deletion protection for the specified proxy.

            >>> client.update_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', attributes=[{'key': 'deletion_protection.enabled', 'value': 'true'}])
            To change the Envoy log level
            The following example changes the Envoy log level for the specified proxy to debug.

            >>> client.update_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', attributes=[{'key': 'envoy.log_level', 'value': 'debug'}])
            To change the log level for specific Envoy components
            The following example changes the log level for the http and router Envoy components on the specified proxy to debug. Components that aren't specified use the log level set by envoy.log_level.

            >>> client.update_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', attributes=[{'key': 'envoy.component_log_level', 'value': 'http:debug,router:debug'}])
            To enable AWS WAF fail open
            The following example enables AWS WAF fail open for the specified proxy.

            >>> client.update_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', attributes=[{'key': 'waf.fail_open.enabled', 'value': 'true'}])
        """

        def _handler(
            req: "OperationRequest[capo_elb_proxy.types.update_proxy_attributes_request.UpdateProxyAttributesRequest]",
        ) -> OperationResponse[
            "capo_elb_proxy.types.update_proxy_attributes_response.UpdateProxyAttributesResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.update_proxy_attributes

            output, http_response = (
                capo_elb_proxy._operations.elb_proxy.update_proxy_attributes.update_proxy_attributes(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateProxyAttributes")
        )
        input_: capo_elb_proxy.types.update_proxy_attributes_request.UpdateProxyAttributesRequest = {
            "proxy_identifier": proxy_identifier,
            "attributes": attributes,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_proxy_configuration(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[ELBProxyClientConfig] = None,
        configuration_file: Optional[
            "capo_elb_proxy.types.configuration_file.ConfigurationFile"
        ] = None,
        configuration_archive: Optional[
            "capo_elb_proxy.types.configuration_archive.ConfigurationArchive"
        ] = None,
        reset_configuration_archive: Optional[bool] = None,
        customer_kms_key_arn: Optional[
            "capo_elb_proxy.types.customer_kms_key_arn.CustomerKmsKeyArn"
        ] = None,
        reset_customer_kms_key_arn: Optional[bool] = None,
    ) -> "capo_elb_proxy.types.update_proxy_configuration_response.UpdateProxyConfigurationResponse":
        """Updates the configuration for the specified proxy. You can update the configuration file, the configuration archive, or both.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            configuration_file (capo_elb_proxy.types.configuration_file.ConfigurationFile, optional): The updated configuration file for the proxy. If you don't specify a value, the existing configuration file is unchanged.
            configuration_archive (capo_elb_proxy.types.configuration_archive.ConfigurationArchive, optional): The updated configuration archive for the proxy. If you don't specify a value, the existing configuration archive is unchanged.
            reset_configuration_archive (bool, optional): Indicates whether to remove the configuration archive from the proxy.
            customer_kms_key_arn (str, optional): The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content. Specify a new ARN to set or rotate the key. If you don't specify a value, the existing key is unchanged.
            reset_customer_kms_key_arn (bool, optional): Indicates whether to remove the customer managed KMS key from the proxy and use the default service-owned key.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.prior_request_not_completed_exception.PriorRequestNotCompletedException: The request could not be completed because a prior request has not yet completed.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To update the configuration for a proxy
            The following example replaces the configuration file for the specified proxy. You can use the update ID in the output to track the progress of the update.

            >>> client.update_proxy_configuration(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', configuration_file={'configurationBytes': 'c3RhdGljX3Jlc291cmNlczoKICBsaXN0ZW5lcnM6IFtdCg=='})
        """

        def _handler(
            req: "OperationRequest[capo_elb_proxy.types.update_proxy_configuration_request.UpdateProxyConfigurationRequest]",
        ) -> OperationResponse[
            "capo_elb_proxy.types.update_proxy_configuration_response.UpdateProxyConfigurationResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.update_proxy_configuration

            output, http_response = (
                capo_elb_proxy._operations.elb_proxy.update_proxy_configuration.update_proxy_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_elb_proxy.types.update_proxy_configuration_request.UpdateProxyConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_elb_proxy.types.update_proxy_configuration_request

            return capo_elb_proxy.types.update_proxy_configuration_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("UpdateProxyConfiguration", redact_input=_redact_input),
        )
        input_: capo_elb_proxy.types.update_proxy_configuration_request.UpdateProxyConfigurationRequest = {
            "proxy_identifier": proxy_identifier
        }
        if configuration_file is not None:
            input_["configuration_file"] = configuration_file
        if configuration_archive is not None:
            input_["configuration_archive"] = configuration_archive
        if reset_configuration_archive is not None:
            input_["reset_configuration_archive"] = reset_configuration_archive
        if customer_kms_key_arn is not None:
            input_["customer_kms_key_arn"] = customer_kms_key_arn
        if reset_customer_kms_key_arn is not None:
            input_["reset_customer_kms_key_arn"] = reset_customer_kms_key_arn

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output

    def update_proxy_network_configuration(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        vpc_configuration: "capo_elb_proxy.types.update_proxy_vpc_configuration.UpdateProxyVpcConfiguration",
        config_overrides: Optional[ELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.update_proxy_network_configuration_response.UpdateProxyNetworkConfigurationResponse":
        """Updates the network configuration for the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            vpc_configuration (capo_elb_proxy.types.update_proxy_vpc_configuration.UpdateProxyVpcConfiguration): The updated VPC configuration for the proxy.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To update the network configuration for a proxy
            The following example replaces the security groups for the specified proxy. The subnets don't change.

            >>> client.update_proxy_network_configuration(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', vpc_configuration={'securityGroups': [{'securityGroupId': 'sg-1a2b3c4d'}]})
        """

        def _handler(
            req: "OperationRequest[capo_elb_proxy.types.update_proxy_network_configuration_request.UpdateProxyNetworkConfigurationRequest]",
        ) -> OperationResponse[
            "capo_elb_proxy.types.update_proxy_network_configuration_response.UpdateProxyNetworkConfigurationResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.update_proxy_network_configuration

            output, http_response = (
                capo_elb_proxy._operations.elb_proxy.update_proxy_network_configuration.update_proxy_network_configuration(
                    req.options, req.input
                )
            )
            return OperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateProxyNetworkConfiguration")
        )
        input_: capo_elb_proxy.types.update_proxy_network_configuration_request.UpdateProxyNetworkConfigurationRequest = {
            "proxy_identifier": proxy_identifier,
            "vpc_configuration": vpc_configuration,
        }

        response = execute_pipeline(
            OperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        response.response.close()
        return response.output


class AsyncProxy:
    def __init__(self, service: AsyncELBProxyClient) -> None:
        self._service = service

    async def create(
        self,
        *,
        name: "capo_elb_proxy.types.proxy_name.ProxyName",
        type: "capo_elb_proxy.types.proxy_type.ProxyType",
        proxy_version: "capo_elb_proxy.types.proxy_version.ProxyVersion",
        role_arn: "capo_elb_proxy.types.iam_role_arn.IamRoleArn",
        configuration: "capo_elb_proxy.types.proxy_configuration.ProxyConfiguration",
        network_configuration: "capo_elb_proxy.types.proxy_network_user_configuration.ProxyNetworkUserConfiguration",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        attributes: Optional[
            "capo_elb_proxy.types.proxy_attribute_list.ProxyAttributeList"
        ] = None,
        customer_kms_key_arn: Optional[
            "capo_elb_proxy.types.customer_kms_key_arn.CustomerKmsKeyArn"
        ] = None,
        tags: Optional["capo_elb_proxy.types.tag_map.TagMap"] = None,
        client_token: Optional["capo_elb_proxy.types.client_token.ClientToken"] = None,
    ) -> "capo_elb_proxy.types.create_proxy_response.CreateProxyResponse":
        """Creates a proxy. A proxy is a fully managed, Envoy-based proxy that runs your Envoy configuration on Amazon EC2 instances inside your own virtual private cloud (VPC). AWS provisions and scales the proxy, upgrades the Envoy version, patches the operating system, and monitors its health.

        Args:
            name (str): The name of the proxy. The name must be unique within your account for the Region. The valid characters are a-z, 0-9, and hyphens (-). You can't use a hyphen as the first or last character.
            type (capo_elb_proxy.types.proxy_type.ProxyType): The type of proxy.
            proxy_version (str): The version of the proxy software, in `major.minor` format.
            role_arn (str): The Amazon Resource Name (ARN) of the IAM role that provides permissions to the code that your Envoy configuration runs on the proxy, such as filters and extensions. These are the permissions that this code needs when it calls AWS services.
            configuration (capo_elb_proxy.types.proxy_configuration.ProxyConfiguration): The configuration for the proxy.
            network_configuration (capo_elb_proxy.types.proxy_network_user_configuration.ProxyNetworkUserConfiguration): The network configuration for the proxy.
            attributes (list[capo_elb_proxy.types.attribute.Attribute], optional): The attributes for the proxy. Attributes can be changed after creation. Attributes that you don't specify are set to their default values.
            customer_kms_key_arn (str, optional): The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content. If you don't specify a key, the default service-owned key is used.
            tags (dict[str, str], optional): The tags for the proxy.
            client_token (str, optional): A unique, case-sensitive identifier that you provide to ensure the idempotency of the request.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_elb_proxy.errors.operation_not_permitted_exception.OperationNotPermittedException: The requested operation is not permitted.
            capo_elb_proxy.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To create a proxy
            The following example creates a proxy with the specified name, Envoy version, IAM role, and configuration file. The proxy is internet-facing over IPv4, runs in the specified subnets with the specified security group, and has deletion protection enabled.

            >>> await client.create(name='my-proxy', type='envoy', proxy_version='1.40', role_arn='arn:aws:iam::123456789012:role/my-proxy-role', configuration={'configurationFile': {'configurationBytes': 'c3RhdGljX3Jlc291cmNlczoge30K'}}, network_configuration={'ipConfiguration': {'ipAddressingConfiguration': {'ipv4Addressability': 'internet-facing', 'ipv6Addressability': 'off'}}, 'vpcConfiguration': {'subnets': [{'subnetId': 'subnet-8360a9e7'}, {'subnetId': 'subnet-b7d581c0'}], 'securityGroups': [{'securityGroupId': 'sg-903004f8'}]}}, attributes=[{'key': 'deletion_protection.enabled', 'value': 'true'}], tags={'Environment': 'production'})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.create_proxy_request.CreateProxyRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.create_proxy_response.CreateProxyResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.create_proxy

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.create_proxy.async_create_proxy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_elb_proxy.types.create_proxy_request.CreateProxyRequest",
        ) -> dict[str, Any]:
            import capo_elb_proxy.types.create_proxy_request

            return capo_elb_proxy.types.create_proxy_request._redact_sensitive(input_)

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("CreateProxy", redact_input=_redact_input),
        )
        input_: capo_elb_proxy.types.create_proxy_request.CreateProxyRequest = {
            "name": name,
            "type": type,
            "proxy_version": proxy_version,
            "role_arn": role_arn,
            "configuration": configuration,
            "network_configuration": network_configuration,
        }
        if attributes is not None:
            input_["attributes"] = attributes
        if customer_kms_key_arn is not None:
            input_["customer_kms_key_arn"] = customer_kms_key_arn
        if tags is not None:
            input_["tags"] = tags
        if client_token is None:
            client_token = str(uuid.uuid4())
        input_["client_token"] = client_token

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
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.get_proxy_response.GetProxyResponse":
        """Retrieves information about the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about a proxy
            The following example gets information about the specified proxy.

            >>> await client.read(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.get_proxy_request.GetProxyRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.get_proxy_response.GetProxyResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.get_proxy

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.get_proxy.async_get_proxy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetProxy")
        )
        input_: capo_elb_proxy.types.get_proxy_request.GetProxyRequest = {
            "proxy_identifier": proxy_identifier
        }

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
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.delete_proxy_response.DeleteProxyResponse":
        """Deletes a proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.operation_not_permitted_exception.OperationNotPermittedException: The requested operation is not permitted.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To delete a proxy
            The following example deletes the specified proxy. You must turn off deletion protection before you can delete a proxy.

            >>> await client.delete(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.delete_proxy_request.DeleteProxyRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.delete_proxy_response.DeleteProxyResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.delete_proxy

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.delete_proxy.async_delete_proxy(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DeleteProxy")
        )
        input_: capo_elb_proxy.types.delete_proxy_request.DeleteProxyRequest = {
            "proxy_identifier": proxy_identifier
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
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_elb_proxy.types.next_token.NextToken"] = None,
    ) -> "capo_elb_proxy.types.list_proxies_response.ListProxiesResponse":
        """Lists the proxies owned by the caller account.

        Args:
            max_results (int, optional): The maximum number of results to return.
            next_token (str, optional): A pagination token for the next page of results.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list your proxies
            The following example lists the proxies owned by the calling account.

            >>> await client.list()
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.list_proxies_request.ListProxiesRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.list_proxies_response.ListProxiesResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.list_proxies

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.list_proxies.async_list_proxies(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListProxies")
        )
        input_: capo_elb_proxy.types.list_proxies_request.ListProxiesRequest = {}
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

    async def associate_certificate(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        certificate_identifier: "capo_elb_proxy.types.certificate_identifier.CertificateIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.associate_certificate_response.AssociateCertificateResponse":
        """Associates an ACM certificate with the specified Proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            certificate_identifier (str): The Amazon Resource Name (ARN) of the ACM certificate.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.service_quota_exceeded_exception.ServiceQuotaExceededException: The request would cause a service quota to be exceeded.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To associate a certificate with a proxy
            The following example associates the specified ACM certificate with the specified proxy.

            >>> await client.associate_certificate(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', certificate_identifier='arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.associate_certificate_request.AssociateCertificateRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.associate_certificate_response.AssociateCertificateResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.associate_certificate

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.associate_certificate.async_associate_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("AssociateCertificate")
        )
        input_: capo_elb_proxy.types.associate_certificate_request.AssociateCertificateRequest = {
            "proxy_identifier": proxy_identifier,
            "certificate_identifier": certificate_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def disassociate_certificate(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        certificate_identifier: "capo_elb_proxy.types.certificate_identifier.CertificateIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.disassociate_certificate_response.DisassociateCertificateResponse":
        """Disassociates an ACM certificate from the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            certificate_identifier (str): The Amazon Resource Name (ARN) of the ACM certificate.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.conflict_exception.ConflictException: The request conflicts with the current state of the resource.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To disassociate a certificate from a proxy
            The following example disassociates the specified ACM certificate from the specified proxy.

            >>> await client.disassociate_certificate(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', certificate_identifier='arn:aws:acm:us-east-1:123456789012:certificate/12345678-1234-1234-1234-123456789012')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.disassociate_certificate_request.DisassociateCertificateRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.disassociate_certificate_response.DisassociateCertificateResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.disassociate_certificate

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.disassociate_certificate.async_disassociate_certificate(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("DisassociateCertificate")
        )
        input_: capo_elb_proxy.types.disassociate_certificate_request.DisassociateCertificateRequest = {
            "proxy_identifier": proxy_identifier,
            "certificate_identifier": certificate_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_proxy_attributes(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> (
        "capo_elb_proxy.types.get_proxy_attributes_response.GetProxyAttributesResponse"
    ):
        """Retrieves the attributes for the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get the attributes for a proxy
            The following example gets the attributes for the specified proxy. The output includes the default value of each attribute that you can update.

            >>> await client.get_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.get_proxy_attributes_request.GetProxyAttributesRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.get_proxy_attributes_response.GetProxyAttributesResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.get_proxy_attributes

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.get_proxy_attributes.async_get_proxy_attributes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetProxyAttributes")
        )
        input_: capo_elb_proxy.types.get_proxy_attributes_request.GetProxyAttributesRequest = {
            "proxy_identifier": proxy_identifier
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_proxy_configuration_contents(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        include_config_file: Optional[bool] = None,
        include_config_archive: Optional[bool] = None,
    ) -> "capo_elb_proxy.types.get_proxy_configuration_contents_response.GetProxyConfigurationContentsResponse":
        """Retrieves the configuration file, the configuration archive, or both for the specified proxy. This operation is separate from GetProxy so that you can grant access to proxy metadata without granting access to the configuration content.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            include_config_file (bool, optional): Indicates whether to include the configuration file contents in the response. The default is `false`.
            include_config_archive (bool, optional): Indicates whether to include the configuration archive contents in the response. The default is `false`.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get the configuration for a proxy
            The following example gets the configuration file for the specified proxy. The configuration archive isn't included.

            >>> await client.get_proxy_configuration_contents(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', include_config_file=True, include_config_archive=False)
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.get_proxy_configuration_contents_request.GetProxyConfigurationContentsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.get_proxy_configuration_contents_response.GetProxyConfigurationContentsResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.get_proxy_configuration_contents

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.get_proxy_configuration_contents.async_get_proxy_configuration_contents(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_output(
            output: "capo_elb_proxy.types.get_proxy_configuration_contents_response.GetProxyConfigurationContentsResponse",
        ) -> dict[str, Any]:
            import capo_elb_proxy.types.get_proxy_configuration_contents_response

            return capo_elb_proxy.types.get_proxy_configuration_contents_response._redact_sensitive(
                output
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging(
                "GetProxyConfigurationContents", redact_output=_redact_output
            ),
        )
        input_: capo_elb_proxy.types.get_proxy_configuration_contents_request.GetProxyConfigurationContentsRequest = {
            "proxy_identifier": proxy_identifier
        }
        if include_config_file is not None:
            input_["include_config_file"] = include_config_file
        if include_config_archive is not None:
            input_["include_config_archive"] = include_config_archive

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def get_proxy_update(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        update_identifier: "capo_elb_proxy.types.proxy_update_identifier.ProxyUpdateIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.get_proxy_update_response.GetProxyUpdateResponse":
        """Retrieves information about the specified proxy update.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            update_identifier (str): The ID of the update.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To get information about a proxy update
            The following example gets information about the specified update for the specified proxy. The configuration is valid and was applied to all proxy nodes.

            >>> await client.get_proxy_update(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', update_identifier='a1b2c3d4-5678-90ab-cdef-EXAMPLE11111')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.get_proxy_update_request.GetProxyUpdateRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.get_proxy_update_response.GetProxyUpdateResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.get_proxy_update

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.get_proxy_update.async_get_proxy_update(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("GetProxyUpdate")
        )
        input_: capo_elb_proxy.types.get_proxy_update_request.GetProxyUpdateRequest = {
            "proxy_identifier": proxy_identifier,
            "update_identifier": update_identifier,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def list_certificate_associations(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_elb_proxy.types.next_token.NextToken"] = None,
    ) -> "capo_elb_proxy.types.list_certificate_associations_response.ListCertificateAssociationsResponse":
        """Lists the ACM certificate associations for the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            max_results (int, optional): The maximum number of results to return.
            next_token (str, optional): A pagination token for the next page of results.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list the certificate associations for a proxy
            The following example lists the ACM certificates associated with the specified proxy.

            >>> await client.list_certificate_associations(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.list_certificate_associations_request.ListCertificateAssociationsRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.list_certificate_associations_response.ListCertificateAssociationsResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.list_certificate_associations

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.list_certificate_associations.async_list_certificate_associations(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListCertificateAssociations")
        )
        input_: capo_elb_proxy.types.list_certificate_associations_request.ListCertificateAssociationsRequest = {
            "proxy_identifier": proxy_identifier
        }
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

    async def list_proxy_updates(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        max_results: Optional[int] = None,
        next_token: Optional["capo_elb_proxy.types.next_token.NextToken"] = None,
    ) -> "capo_elb_proxy.types.list_proxy_updates_response.ListProxyUpdatesResponse":
        """Lists the updates for the specified proxy, most recently submitted first.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            max_results (int, optional): The maximum number of results to return.
            next_token (str, optional): A pagination token for the next page of results.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To list the updates for a proxy
            The following example lists the updates for the specified proxy.

            >>> await client.list_proxy_updates(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef')
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.list_proxy_updates_request.ListProxyUpdatesRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.list_proxy_updates_response.ListProxyUpdatesResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.list_proxy_updates

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.list_proxy_updates.async_list_proxy_updates(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("ListProxyUpdates")
        )
        input_: capo_elb_proxy.types.list_proxy_updates_request.ListProxyUpdatesRequest = {
            "proxy_identifier": proxy_identifier
        }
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

    async def update_proxy_attributes(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        attributes: "capo_elb_proxy.types.proxy_attribute_list.ProxyAttributeList",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.update_proxy_attributes_response.UpdateProxyAttributesResponse":
        """Updates the attributes for the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            attributes (list[capo_elb_proxy.types.attribute.Attribute]): The attributes to update. Attributes that you don't specify are unchanged.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To enable deletion protection
            The following example enables deletion protection for the specified proxy.

            >>> await client.update_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', attributes=[{'key': 'deletion_protection.enabled', 'value': 'true'}])
            To change the Envoy log level
            The following example changes the Envoy log level for the specified proxy to debug.

            >>> await client.update_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', attributes=[{'key': 'envoy.log_level', 'value': 'debug'}])
            To change the log level for specific Envoy components
            The following example changes the log level for the http and router Envoy components on the specified proxy to debug. Components that aren't specified use the log level set by envoy.log_level.

            >>> await client.update_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', attributes=[{'key': 'envoy.component_log_level', 'value': 'http:debug,router:debug'}])
            To enable AWS WAF fail open
            The following example enables AWS WAF fail open for the specified proxy.

            >>> await client.update_proxy_attributes(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', attributes=[{'key': 'waf.fail_open.enabled', 'value': 'true'}])
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.update_proxy_attributes_request.UpdateProxyAttributesRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.update_proxy_attributes_response.UpdateProxyAttributesResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.update_proxy_attributes

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.update_proxy_attributes.async_update_proxy_attributes(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateProxyAttributes")
        )
        input_: capo_elb_proxy.types.update_proxy_attributes_request.UpdateProxyAttributesRequest = {
            "proxy_identifier": proxy_identifier,
            "attributes": attributes,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_proxy_configuration(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
        configuration_file: Optional[
            "capo_elb_proxy.types.configuration_file.ConfigurationFile"
        ] = None,
        configuration_archive: Optional[
            "capo_elb_proxy.types.configuration_archive.ConfigurationArchive"
        ] = None,
        reset_configuration_archive: Optional[bool] = None,
        customer_kms_key_arn: Optional[
            "capo_elb_proxy.types.customer_kms_key_arn.CustomerKmsKeyArn"
        ] = None,
        reset_customer_kms_key_arn: Optional[bool] = None,
    ) -> "capo_elb_proxy.types.update_proxy_configuration_response.UpdateProxyConfigurationResponse":
        """Updates the configuration for the specified proxy. You can update the configuration file, the configuration archive, or both.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            configuration_file (capo_elb_proxy.types.configuration_file.ConfigurationFile, optional): The updated configuration file for the proxy. If you don't specify a value, the existing configuration file is unchanged.
            configuration_archive (capo_elb_proxy.types.configuration_archive.ConfigurationArchive, optional): The updated configuration archive for the proxy. If you don't specify a value, the existing configuration archive is unchanged.
            reset_configuration_archive (bool, optional): Indicates whether to remove the configuration archive from the proxy.
            customer_kms_key_arn (str, optional): The Amazon Resource Name (ARN) of the customer managed KMS key used to encrypt the proxy's configuration content. Specify a new ARN to set or rotate the key. If you don't specify a value, the existing key is unchanged.
            reset_customer_kms_key_arn (bool, optional): Indicates whether to remove the customer managed KMS key from the proxy and use the default service-owned key.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.prior_request_not_completed_exception.PriorRequestNotCompletedException: The request could not be completed because a prior request has not yet completed.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To update the configuration for a proxy
            The following example replaces the configuration file for the specified proxy. You can use the update ID in the output to track the progress of the update.

            >>> await client.update_proxy_configuration(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', configuration_file={'configurationBytes': 'c3RhdGljX3Jlc291cmNlczoKICBsaXN0ZW5lcnM6IFtdCg=='})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.update_proxy_configuration_request.UpdateProxyConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.update_proxy_configuration_response.UpdateProxyConfigurationResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.update_proxy_configuration

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.update_proxy_configuration.async_update_proxy_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        def _redact_input(
            input_: "capo_elb_proxy.types.update_proxy_configuration_request.UpdateProxyConfigurationRequest",
        ) -> dict[str, Any]:
            import capo_elb_proxy.types.update_proxy_configuration_request

            return capo_elb_proxy.types.update_proxy_configuration_request._redact_sensitive(
                input_
            )

        interceptors_, options_ = self._service._operation_options(
            config_overrides,
            OperationLogging("UpdateProxyConfiguration", redact_input=_redact_input),
        )
        input_: capo_elb_proxy.types.update_proxy_configuration_request.UpdateProxyConfigurationRequest = {
            "proxy_identifier": proxy_identifier
        }
        if configuration_file is not None:
            input_["configuration_file"] = configuration_file
        if configuration_archive is not None:
            input_["configuration_archive"] = configuration_archive
        if reset_configuration_archive is not None:
            input_["reset_configuration_archive"] = reset_configuration_archive
        if customer_kms_key_arn is not None:
            input_["customer_kms_key_arn"] = customer_kms_key_arn
        if reset_customer_kms_key_arn is not None:
            input_["reset_customer_kms_key_arn"] = reset_customer_kms_key_arn

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

    async def update_proxy_network_configuration(
        self,
        *,
        proxy_identifier: "capo_elb_proxy.types.proxy_identifier.ProxyIdentifier",
        vpc_configuration: "capo_elb_proxy.types.update_proxy_vpc_configuration.UpdateProxyVpcConfiguration",
        config_overrides: Optional[AsyncELBProxyClientConfig] = None,
    ) -> "capo_elb_proxy.types.update_proxy_network_configuration_response.UpdateProxyNetworkConfigurationResponse":
        """Updates the network configuration for the specified proxy.

        Args:
            proxy_identifier (str): The Amazon Resource Name (ARN) of the proxy.
            vpc_configuration (capo_elb_proxy.types.update_proxy_vpc_configuration.UpdateProxyVpcConfiguration): The updated VPC configuration for the proxy.

        Raises:
            capo_elb_proxy.errors.internal_server_exception.InternalServerException: An unexpected error occurred while processing the request.
            capo_elb_proxy.errors.throttling_exception.ThrottlingException: The limit on the number of requests per second was exceeded.
            capo_elb_proxy.errors.access_denied_exception.AccessDeniedException: The user does not have sufficient access to perform this action.
            capo_elb_proxy.errors.resource_not_found_exception.ResourceNotFoundException: The request references a resource that does not exist.
            capo_elb_proxy.errors.validation_exception.ValidationException: The input does not satisfy the constraints specified by an AWS service.
            capo_elb_proxy.errors.UnknownServiceError: The service returned an error code this client does not model.

        Examples:
            To update the network configuration for a proxy
            The following example replaces the security groups for the specified proxy. The subnets don't change.

            >>> await client.update_proxy_network_configuration(proxy_identifier='arn:aws:elasticloadbalancing:us-east-1:123456789012:proxy/my-proxy:0123456789abcdef', vpc_configuration={'securityGroups': [{'securityGroupId': 'sg-1a2b3c4d'}]})
        """

        async def _handler(
            req: "AsyncOperationRequest[capo_elb_proxy.types.update_proxy_network_configuration_request.UpdateProxyNetworkConfigurationRequest]",
        ) -> AsyncOperationResponse[
            "capo_elb_proxy.types.update_proxy_network_configuration_response.UpdateProxyNetworkConfigurationResponse"
        ]:
            import capo_elb_proxy._operations.elb_proxy.update_proxy_network_configuration

            (
                output,
                http_response,
            ) = await capo_elb_proxy._operations.elb_proxy.update_proxy_network_configuration.async_update_proxy_network_configuration(
                req.options, req.input
            )
            return AsyncOperationResponse(output=output, response=http_response)

        interceptors_, options_ = self._service._operation_options(
            config_overrides, OperationLogging("UpdateProxyNetworkConfiguration")
        )
        input_: capo_elb_proxy.types.update_proxy_network_configuration_request.UpdateProxyNetworkConfigurationRequest = {
            "proxy_identifier": proxy_identifier,
            "vpc_configuration": vpc_configuration,
        }

        response = await aexecute_pipeline(
            AsyncOperationRequest(input=input_, options=options_),
            handler=_handler,
            interceptors=list(interceptors_),
        )
        await response.response.aclose()
        return response.output

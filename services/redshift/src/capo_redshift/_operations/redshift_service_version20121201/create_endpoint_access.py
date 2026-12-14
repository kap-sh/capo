"""Generated from Smithy shape ``com.amazonaws.redshift#CreateEndpointAccess``."""

from __future__ import annotations

from typing import Any
from urllib.parse import urlencode

import zapros
from typing_extensions import Never

import capo_redshift._auth._signers
import capo_redshift._auth._sigv4
import capo_redshift._protocol.eventstream
import capo_redshift.errors.access_to_cluster_denied_fault
import capo_redshift.errors.cluster_not_found_fault
import capo_redshift.errors.cluster_subnet_group_not_found_fault
import capo_redshift.errors.endpoint_already_exists_fault
import capo_redshift.errors.endpoints_per_authorization_limit_exceeded_fault
import capo_redshift.errors.endpoints_per_cluster_limit_exceeded_fault
import capo_redshift.errors.invalid_cluster_security_group_state_fault
import capo_redshift.errors.invalid_cluster_state_fault
import capo_redshift.errors.unauthorized_operation
import capo_redshift.errors.unsupported_operation_fault
import capo_redshift.types.create_endpoint_access_message
import capo_redshift.types.endpoint_access
import capo_redshift.types.t_stamp
import capo_redshift.types.vpc_endpoint
import capo_redshift.types.vpc_security_group_id_list
import capo_redshift.types.vpc_security_group_membership_list
from capo_redshift._protocol.errors import find_error_element, parse_error_metadata
from capo_redshift._protocol.xml import fromstring
from capo_redshift._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_redshift._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_redshift.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    root = fromstring(response.read())
    code, message = parse_error_metadata(root)
    error_el = find_error_element(root)
    match code:
        case "AccessToClusterDenied":
            raise capo_redshift.errors.access_to_cluster_denied_fault.AccessToClusterDeniedFault.from_query(
                error_el, message, response=response
            )
        case "ClusterNotFound":
            raise capo_redshift.errors.cluster_not_found_fault.ClusterNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "ClusterSubnetGroupNotFoundFault":
            raise capo_redshift.errors.cluster_subnet_group_not_found_fault.ClusterSubnetGroupNotFoundFault.from_query(
                error_el, message, response=response
            )
        case "EndpointAlreadyExists":
            raise capo_redshift.errors.endpoint_already_exists_fault.EndpointAlreadyExistsFault.from_query(
                error_el, message, response=response
            )
        case "EndpointsPerAuthorizationLimitExceeded":
            raise capo_redshift.errors.endpoints_per_authorization_limit_exceeded_fault.EndpointsPerAuthorizationLimitExceededFault.from_query(
                error_el, message, response=response
            )
        case "EndpointsPerClusterLimitExceeded":
            raise capo_redshift.errors.endpoints_per_cluster_limit_exceeded_fault.EndpointsPerClusterLimitExceededFault.from_query(
                error_el, message, response=response
            )
        case "InvalidClusterSecurityGroupState":
            raise capo_redshift.errors.invalid_cluster_security_group_state_fault.InvalidClusterSecurityGroupStateFault.from_query(
                error_el, message, response=response
            )
        case "InvalidClusterState":
            raise capo_redshift.errors.invalid_cluster_state_fault.InvalidClusterStateFault.from_query(
                error_el, message, response=response
            )
        case "UnauthorizedOperation":
            raise capo_redshift.errors.unauthorized_operation.UnauthorizedOperation.from_query(
                error_el, message, response=response
            )
        case "UnsupportedOperation":
            raise capo_redshift.errors.unsupported_operation_fault.UnsupportedOperationFault.from_query(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_redshift.types.endpoint_access.EndpointAccess:
    root = fromstring(response.read())
    result = root.find("CreateEndpointAccessResult")
    out: capo_redshift.types.endpoint_access.EndpointAccess = (
        capo_redshift.types.endpoint_access.deserialize_query(
            result if result is not None else root
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_redshift.types.endpoint_access.EndpointAccess:
    root = fromstring(await response.aread())
    result = root.find("CreateEndpointAccessResult")
    out: capo_redshift.types.endpoint_access.EndpointAccess = (
        capo_redshift.types.endpoint_access.deserialize_query(
            result if result is not None else root
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_redshift._auth._signers.Signer | None:
    name_to_schema = {s["name"]: s for s in (auth_schemes or [])}  # noqa: F841
    if (
        options.credentials_provider is not None
        and name_to_schema
        and not name_to_schema.keys() & {"sigv4", "sigv4-s3express"}
    ):
        raise RuntimeError(
            "Endpoint requires an unsupported auth scheme: " + ", ".join(name_to_schema)
        )
    if options.credentials_provider is not None:
        endpoint_scheme = name_to_schema.get("sigv4") or name_to_schema.get(
            "sigv4-s3express"
        )
        if endpoint_scheme is not None or not name_to_schema:
            sigv4_config = capo_redshift._auth._sigv4.build_sigv4_auth_scheme(
                "redshift", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_redshift._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_redshift.types.create_endpoint_access_message.CreateEndpointAccessMessage,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    pairs: list[tuple[str, str]] = []
    pairs.append(("Action", "CreateEndpointAccess"))
    pairs.append(("Version", "2012-12-01"))
    capo_redshift.types.create_endpoint_access_message.serialize_query(
        input_, pairs, ""
    )
    body: bytes | None = urlencode(pairs).encode()
    headers["content-type"] = "application/x-www-form-urlencoded"
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url, "POST", headers=headers, body=body, context={"signer": signer}
    )


def create_endpoint_access(
    options: OperationOptions,
    input_: capo_redshift.types.create_endpoint_access_message.CreateEndpointAccessMessage,
) -> tuple[capo_redshift.types.endpoint_access.EndpointAccess, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_create_endpoint_access(
    options: AsyncOperationOptions,
    input_: capo_redshift.types.create_endpoint_access_message.CreateEndpointAccessMessage,
) -> tuple[capo_redshift.types.endpoint_access.EndpointAccess, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise

"""Generated from Smithy shape ``com.amazonaws.licensemanager#CheckoutBorrowLicense``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_license_manager._auth._signers
import capo_license_manager._auth._sigv4
import capo_license_manager._protocol.eventstream
import capo_license_manager.errors.access_denied_exception
import capo_license_manager.errors.authorization_exception
import capo_license_manager.errors.entitlement_not_allowed_exception
import capo_license_manager.errors.invalid_parameter_value_exception
import capo_license_manager.errors.no_entitlements_allowed_exception
import capo_license_manager.errors.rate_limit_exceeded_exception
import capo_license_manager.errors.redirect_exception
import capo_license_manager.errors.resource_not_found_exception
import capo_license_manager.errors.server_internal_exception
import capo_license_manager.errors.unsupported_digital_signature_method_exception
import capo_license_manager.errors.validation_exception
import capo_license_manager.types.checkout_borrow_license_request
import capo_license_manager.types.checkout_borrow_license_response
import capo_license_manager.types.digital_signature_method
import capo_license_manager.types.entitlement_data_list
import capo_license_manager.types.metadata_list
from capo_license_manager._protocol.errors import parse_error_metadata_json
from capo_license_manager._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_license_manager._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_license_manager.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_license_manager.errors.access_denied_exception.AccessDeniedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "AuthorizationException":
            raise capo_license_manager.errors.authorization_exception.AuthorizationException._from_aws_json_1_1(
                data, message, response=response
            )
        case "EntitlementNotAllowedException":
            raise capo_license_manager.errors.entitlement_not_allowed_exception.EntitlementNotAllowedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidParameterValueException":
            raise capo_license_manager.errors.invalid_parameter_value_exception.InvalidParameterValueException._from_aws_json_1_1(
                data, message, response=response
            )
        case "NoEntitlementsAllowedException":
            raise capo_license_manager.errors.no_entitlements_allowed_exception.NoEntitlementsAllowedException._from_aws_json_1_1(
                data, message, response=response
            )
        case "RateLimitExceededException":
            raise capo_license_manager.errors.rate_limit_exceeded_exception.RateLimitExceededException._from_aws_json_1_1(
                data, message, response=response
            )
        case "RedirectException":
            raise capo_license_manager.errors.redirect_exception.RedirectException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_license_manager.errors.resource_not_found_exception.ResourceNotFoundException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ServerInternalException":
            raise capo_license_manager.errors.server_internal_exception.ServerInternalException._from_aws_json_1_1(
                data, message, response=response
            )
        case "UnsupportedDigitalSignatureMethodException":
            raise capo_license_manager.errors.unsupported_digital_signature_method_exception.UnsupportedDigitalSignatureMethodException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_license_manager.errors.validation_exception.ValidationException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_license_manager.types.checkout_borrow_license_response.CheckoutBorrowLicenseResponse:
    out: capo_license_manager.types.checkout_borrow_license_response.CheckoutBorrowLicenseResponse = capo_license_manager.types.checkout_borrow_license_response._deserialize_aws_json_1_1(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_license_manager.types.checkout_borrow_license_response.CheckoutBorrowLicenseResponse:
    out: capo_license_manager.types.checkout_borrow_license_response.CheckoutBorrowLicenseResponse = capo_license_manager.types.checkout_borrow_license_response._deserialize_aws_json_1_1(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_license_manager._auth._signers.Signer | None:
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
            sigv4_config = capo_license_manager._auth._sigv4.build_sigv4_auth_scheme(
                "license-manager", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_license_manager._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_license_manager.types.checkout_borrow_license_request.CheckoutBorrowLicenseRequest,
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
    headers["X-Amz-Target"] = "AWSLicenseManager.CheckoutBorrowLicense"
    body: bytes | None = json.dumps(
        capo_license_manager.types.checkout_borrow_license_request._serialize_aws_json_1_1(
            input_
        ),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/x-amz-json-1.1"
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


def checkout_borrow_license(
    options: OperationOptions,
    input_: capo_license_manager.types.checkout_borrow_license_request.CheckoutBorrowLicenseRequest,
) -> tuple[
    capo_license_manager.types.checkout_borrow_license_response.CheckoutBorrowLicenseResponse,
    zapros.Response,
]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_checkout_borrow_license(
    options: AsyncOperationOptions,
    input_: capo_license_manager.types.checkout_borrow_license_request.CheckoutBorrowLicenseRequest,
) -> tuple[
    capo_license_manager.types.checkout_borrow_license_response.CheckoutBorrowLicenseResponse,
    zapros.Response,
]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise

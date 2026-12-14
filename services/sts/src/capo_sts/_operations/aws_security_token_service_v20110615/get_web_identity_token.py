"""Generated from Smithy shape ``com.amazonaws.sts#GetWebIdentityToken``."""

from __future__ import annotations

from typing import Any
from urllib.parse import urlencode

import zapros
from typing_extensions import Never

import capo_sts._auth._signers
import capo_sts._auth._sigv4
import capo_sts._auth._sigv4a
import capo_sts._protocol.eventstream
import capo_sts.errors.jwt_payload_size_exceeded_exception
import capo_sts.errors.outbound_web_identity_federation_disabled_exception
import capo_sts.errors.regional_signer_unavailable_exception
import capo_sts.errors.session_duration_escalation_exception
import capo_sts.errors.signer_not_configured_exception
import capo_sts.types.date_type
import capo_sts.types.get_web_identity_token_request
import capo_sts.types.get_web_identity_token_response
import capo_sts.types.tag_list_type
import capo_sts.types.web_identity_token_audience_list_type
import capo_sts.types.web_identity_token_subject_mode_type
import capo_sts.types.web_identity_token_type_type
from capo_sts._protocol.errors import find_error_element, parse_error_metadata
from capo_sts._protocol.xml import fromstring
from capo_sts._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_sts._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_sts.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    root = fromstring(response.read())
    code, message = parse_error_metadata(root)
    error_el = find_error_element(root)
    match code:
        case "JWTPayloadSizeExceededException":
            raise capo_sts.errors.jwt_payload_size_exceeded_exception.JWTPayloadSizeExceededException.from_query(
                error_el, message, response=response
            )
        case "OutboundWebIdentityFederationDisabledException":
            raise capo_sts.errors.outbound_web_identity_federation_disabled_exception.OutboundWebIdentityFederationDisabledException.from_query(
                error_el, message, response=response
            )
        case "RegionalSignerUnavailableException":
            raise capo_sts.errors.regional_signer_unavailable_exception.RegionalSignerUnavailableException.from_query(
                error_el, message, response=response
            )
        case "SessionDurationEscalationException":
            raise capo_sts.errors.session_duration_escalation_exception.SessionDurationEscalationException.from_query(
                error_el, message, response=response
            )
        case "SignerNotConfiguredException":
            raise capo_sts.errors.signer_not_configured_exception.SignerNotConfiguredException.from_query(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_sts.types.get_web_identity_token_response.GetWebIdentityTokenResponse:
    root = fromstring(response.read())
    result = root.find("GetWebIdentityTokenResult")
    out: capo_sts.types.get_web_identity_token_response.GetWebIdentityTokenResponse = (
        capo_sts.types.get_web_identity_token_response.deserialize_query(
            result if result is not None else root
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_sts.types.get_web_identity_token_response.GetWebIdentityTokenResponse:
    root = fromstring(await response.aread())
    result = root.find("GetWebIdentityTokenResult")
    out: capo_sts.types.get_web_identity_token_response.GetWebIdentityTokenResponse = (
        capo_sts.types.get_web_identity_token_response.deserialize_query(
            result if result is not None else root
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_sts._auth._signers.Signer | None:
    name_to_schema = {s["name"]: s for s in (auth_schemes or [])}  # noqa: F841
    if (
        options.credentials_provider is not None
        and name_to_schema
        and not name_to_schema.keys() & {"sigv4", "sigv4-s3express", "sigv4a"}
    ):
        raise RuntimeError(
            "Endpoint requires an unsupported auth scheme: " + ", ".join(name_to_schema)
        )
    if options.credentials_provider is not None:
        endpoint_scheme = name_to_schema.get("sigv4") or name_to_schema.get(
            "sigv4-s3express"
        )
        if endpoint_scheme is not None or not name_to_schema:
            sigv4_config = capo_sts._auth._sigv4.build_sigv4_auth_scheme(
                "sts", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_sts._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    if options.credentials_provider is not None:
        sigv4a_config = capo_sts._auth._sigv4a.build_sigv4a_auth_scheme(
            "sts", auth_schemes
        )
        if sigv4a_config is not None:
            return capo_sts._auth._signers.SigV4ASigner(
                options.credentials_provider, auth_scheme=sigv4a_config
            )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_sts.types.get_web_identity_token_request.GetWebIdentityTokenRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            UseGlobalEndpoint=options.use_global_endpoint,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    pairs: list[tuple[str, str]] = []
    pairs.append(("Action", "GetWebIdentityToken"))
    pairs.append(("Version", "2011-06-15"))
    capo_sts.types.get_web_identity_token_request.serialize_query(input_, pairs, "")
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


def get_web_identity_token(
    options: OperationOptions,
    input_: capo_sts.types.get_web_identity_token_request.GetWebIdentityTokenRequest,
) -> tuple[
    capo_sts.types.get_web_identity_token_response.GetWebIdentityTokenResponse,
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


async def async_get_web_identity_token(
    options: AsyncOperationOptions,
    input_: capo_sts.types.get_web_identity_token_request.GetWebIdentityTokenRequest,
) -> tuple[
    capo_sts.types.get_web_identity_token_response.GetWebIdentityTokenResponse,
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

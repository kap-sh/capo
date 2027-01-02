"""Generated from Smithy shape ``com.amazonaws.route53globalresolver#UpdateHostedZoneAssociation``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_route53globalresolver._auth._signers
import capo_route53globalresolver._auth._sigv4
import capo_route53globalresolver._protocol.eventstream
import capo_route53globalresolver.errors.access_denied_exception
import capo_route53globalresolver.errors.conflict_exception
import capo_route53globalresolver.errors.internal_server_exception
import capo_route53globalresolver.errors.resource_not_found_exception
import capo_route53globalresolver.errors.service_quota_exceeded_exception
import capo_route53globalresolver.errors.throttling_exception
import capo_route53globalresolver.errors.validation_exception
import capo_route53globalresolver.types.hosted_zone_association_status
import capo_route53globalresolver.types.iso8601_time_string
import capo_route53globalresolver.types.update_hosted_zone_association_input
import capo_route53globalresolver.types.update_hosted_zone_association_output
from capo_route53globalresolver._protocol.errors import parse_error_metadata_json
from capo_route53globalresolver._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_route53globalresolver._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_route53globalresolver.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "AccessDeniedException":
            raise capo_route53globalresolver.errors.access_denied_exception.AccessDeniedException._from_json(
                data, message, response=response
            )
        case "ConflictException":
            raise capo_route53globalresolver.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_route53globalresolver.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_route53globalresolver.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_route53globalresolver.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_route53globalresolver.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_route53globalresolver.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_route53globalresolver.types.update_hosted_zone_association_output.UpdateHostedZoneAssociationOutput:
    out: capo_route53globalresolver.types.update_hosted_zone_association_output.UpdateHostedZoneAssociationOutput = capo_route53globalresolver.types.update_hosted_zone_association_output._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_route53globalresolver.types.update_hosted_zone_association_output.UpdateHostedZoneAssociationOutput:
    out: capo_route53globalresolver.types.update_hosted_zone_association_output.UpdateHostedZoneAssociationOutput = capo_route53globalresolver.types.update_hosted_zone_association_output._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_route53globalresolver._auth._signers.Signer | None:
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
            sigv4_config = (
                capo_route53globalresolver._auth._sigv4.build_sigv4_auth_scheme(
                    "route53globalresolver", options.region, endpoint_scheme
                )
            )
            if sigv4_config is not None:
                return capo_route53globalresolver._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_route53globalresolver.types.update_hosted_zone_association_input.UpdateHostedZoneAssociationInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseFIPS=options.use_fips, Endpoint=options.endpoint, Region=options.region
        )
    )  # noqa: F841
    url = (
        endpoint.url.rstrip("/") + "/hosted-zone-associations/{hostedZoneAssociationId}"
    )
    url = url.replace(
        "{hostedZoneAssociationId}",
        quote(input_["hosted_zone_association_id"], safe=""),
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_route53globalresolver.types.update_hosted_zone_association_input._serialize_json(
            input_
        ),
        allow_nan=False,
    ).encode()
    headers["content-type"] = "application/json"
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url, "PATCH", headers=headers, body=body, context={"signer": signer}
    )


def update_hosted_zone_association(
    options: OperationOptions,
    input_: capo_route53globalresolver.types.update_hosted_zone_association_input.UpdateHostedZoneAssociationInput,
) -> tuple[
    capo_route53globalresolver.types.update_hosted_zone_association_output.UpdateHostedZoneAssociationOutput,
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


async def async_update_hosted_zone_association(
    options: AsyncOperationOptions,
    input_: capo_route53globalresolver.types.update_hosted_zone_association_input.UpdateHostedZoneAssociationInput,
) -> tuple[
    capo_route53globalresolver.types.update_hosted_zone_association_output.UpdateHostedZoneAssociationOutput,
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

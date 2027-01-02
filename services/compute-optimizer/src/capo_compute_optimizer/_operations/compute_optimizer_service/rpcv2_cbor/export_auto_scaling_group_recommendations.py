"""Generated from Smithy shape ``com.amazonaws.computeoptimizer#ExportAutoScalingGroupRecommendations``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_compute_optimizer._auth._signers
import capo_compute_optimizer._auth._sigv4
import capo_compute_optimizer._protocol.eventstream
import capo_compute_optimizer.errors.access_denied_exception
import capo_compute_optimizer.errors.internal_server_exception
import capo_compute_optimizer.errors.invalid_parameter_value_exception
import capo_compute_optimizer.errors.limit_exceeded_exception
import capo_compute_optimizer.errors.missing_authentication_token
import capo_compute_optimizer.errors.opt_in_required_exception
import capo_compute_optimizer.errors.service_unavailable_exception
import capo_compute_optimizer.errors.throttling_exception
import capo_compute_optimizer.types.account_ids
import capo_compute_optimizer.types.export_auto_scaling_group_recommendations_request
import capo_compute_optimizer.types.export_auto_scaling_group_recommendations_response
import capo_compute_optimizer.types.exportable_auto_scaling_group_fields
import capo_compute_optimizer.types.file_format
import capo_compute_optimizer.types.filters
import capo_compute_optimizer.types.recommendation_preferences
import capo_compute_optimizer.types.s3_destination
import capo_compute_optimizer.types.s3_destination_config
from capo_compute_optimizer._protocol import cbor
from capo_compute_optimizer._rule_engine._endpoint_rule_set import (
    EndpointParams,
    resolve,
)
from capo_compute_optimizer._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_compute_optimizer.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data, code, message = cbor.parse_error(response)
    match code:
        case "AccessDeniedException":
            raise capo_compute_optimizer.errors.access_denied_exception.AccessDeniedException._from_cbor(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_compute_optimizer.errors.internal_server_exception.InternalServerException._from_cbor(
                data, message, response=response
            )
        case "InvalidParameterValueException":
            raise capo_compute_optimizer.errors.invalid_parameter_value_exception.InvalidParameterValueException._from_cbor(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_compute_optimizer.errors.limit_exceeded_exception.LimitExceededException._from_cbor(
                data, message, response=response
            )
        case "MissingAuthenticationToken":
            raise capo_compute_optimizer.errors.missing_authentication_token.MissingAuthenticationToken._from_cbor(
                data, message, response=response
            )
        case "OptInRequiredException":
            raise capo_compute_optimizer.errors.opt_in_required_exception.OptInRequiredException._from_cbor(
                data, message, response=response
            )
        case "ServiceUnavailableException":
            raise capo_compute_optimizer.errors.service_unavailable_exception.ServiceUnavailableException._from_cbor(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_compute_optimizer.errors.throttling_exception.ThrottlingException._from_cbor(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_compute_optimizer.types.export_auto_scaling_group_recommendations_response.ExportAutoScalingGroupRecommendationsResponse:
    out: capo_compute_optimizer.types.export_auto_scaling_group_recommendations_response.ExportAutoScalingGroupRecommendationsResponse = capo_compute_optimizer.types.export_auto_scaling_group_recommendations_response._deserialize_cbor(
        cbor.loads(response.read())
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_compute_optimizer.types.export_auto_scaling_group_recommendations_response.ExportAutoScalingGroupRecommendationsResponse:
    out: capo_compute_optimizer.types.export_auto_scaling_group_recommendations_response.ExportAutoScalingGroupRecommendationsResponse = capo_compute_optimizer.types.export_auto_scaling_group_recommendations_response._deserialize_cbor(
        cbor.loads(await response.aread())
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_compute_optimizer._auth._signers.Signer | None:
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
            sigv4_config = capo_compute_optimizer._auth._sigv4.build_sigv4_auth_scheme(
                "compute-optimizer", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_compute_optimizer._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_compute_optimizer.types.export_auto_scaling_group_recommendations_request.ExportAutoScalingGroupRecommendationsRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
        )
    )  # noqa: F841
    url = (
        endpoint.url.rstrip("/")
        + "/service/ComputeOptimizerService/operation/ExportAutoScalingGroupRecommendations"
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["smithy-protocol"] = "rpc-v2-cbor"
    headers["accept"] = "application/cbor"
    body: bytes | None = cbor.dumps(
        capo_compute_optimizer.types.export_auto_scaling_group_recommendations_request._serialize_cbor(
            input_
        )
    )
    headers["content-type"] = "application/cbor"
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


def export_auto_scaling_group_recommendations(
    options: OperationOptions,
    input_: capo_compute_optimizer.types.export_auto_scaling_group_recommendations_request.ExportAutoScalingGroupRecommendationsRequest,
) -> tuple[
    capo_compute_optimizer.types.export_auto_scaling_group_recommendations_response.ExportAutoScalingGroupRecommendationsResponse,
    zapros.Response,
]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if (
            response.status != 200
            or response.headers.get("smithy-protocol") != "rpc-v2-cbor"
        ):
            response.read()
            raise_error(response, handle_error)
        return handle_response(response), response
    except BaseException:
        response.close()
        raise


async def async_export_auto_scaling_group_recommendations(
    options: AsyncOperationOptions,
    input_: capo_compute_optimizer.types.export_auto_scaling_group_recommendations_request.ExportAutoScalingGroupRecommendationsRequest,
) -> tuple[
    capo_compute_optimizer.types.export_auto_scaling_group_recommendations_response.ExportAutoScalingGroupRecommendationsResponse,
    zapros.Response,
]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if (
            response.status != 200
            or response.headers.get("smithy-protocol") != "rpc-v2-cbor"
        ):
            await response.aread()
            raise_error(response, handle_error)
        return await async_handle_response(response), response
    except BaseException:
        await response.aclose()
        raise

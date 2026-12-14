"""Generated from Smithy shape ``com.amazonaws.cloudwatch#PutAnomalyDetector``."""

from __future__ import annotations

from typing import Any
from urllib.parse import urlencode

import zapros
from typing_extensions import Never

import capo_cloudwatch._auth._signers
import capo_cloudwatch._auth._sigv4
import capo_cloudwatch._protocol.eventstream
import capo_cloudwatch.errors.internal_service_fault
import capo_cloudwatch.errors.invalid_parameter_combination_exception
import capo_cloudwatch.errors.invalid_parameter_value_exception
import capo_cloudwatch.errors.limit_exceeded_exception
import capo_cloudwatch.errors.missing_required_parameter_exception
import capo_cloudwatch.types.anomaly_detector_configuration
import capo_cloudwatch.types.dimensions
import capo_cloudwatch.types.metric_characteristics
import capo_cloudwatch.types.metric_math_anomaly_detector
import capo_cloudwatch.types.put_anomaly_detector_input
import capo_cloudwatch.types.put_anomaly_detector_output
import capo_cloudwatch.types.single_metric_anomaly_detector
from capo_cloudwatch._protocol.errors import find_error_element, parse_error_metadata
from capo_cloudwatch._protocol.xml import fromstring
from capo_cloudwatch._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_cloudwatch._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_cloudwatch.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    root = fromstring(response.read())
    code, message = parse_error_metadata(root)
    error_el = find_error_element(root)
    match code:
        case "InternalServiceError":
            raise capo_cloudwatch.errors.internal_service_fault.InternalServiceFault.from_query(
                error_el, message, response=response
            )
        case "InvalidParameterCombination":
            raise capo_cloudwatch.errors.invalid_parameter_combination_exception.InvalidParameterCombinationException.from_query(
                error_el, message, response=response
            )
        case "InvalidParameterValue":
            raise capo_cloudwatch.errors.invalid_parameter_value_exception.InvalidParameterValueException.from_query(
                error_el, message, response=response
            )
        case "LimitExceededException":
            raise capo_cloudwatch.errors.limit_exceeded_exception.LimitExceededException.from_query(
                error_el, message, response=response
            )
        case "MissingParameter":
            raise capo_cloudwatch.errors.missing_required_parameter_exception.MissingRequiredParameterException.from_query(
                error_el, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_cloudwatch.types.put_anomaly_detector_output.PutAnomalyDetectorOutput:
    root = fromstring(response.read())
    result = root.find("PutAnomalyDetectorResult")
    out: capo_cloudwatch.types.put_anomaly_detector_output.PutAnomalyDetectorOutput = (
        capo_cloudwatch.types.put_anomaly_detector_output.deserialize_query(
            result if result is not None else root
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_cloudwatch.types.put_anomaly_detector_output.PutAnomalyDetectorOutput:
    root = fromstring(await response.aread())
    result = root.find("PutAnomalyDetectorResult")
    out: capo_cloudwatch.types.put_anomaly_detector_output.PutAnomalyDetectorOutput = (
        capo_cloudwatch.types.put_anomaly_detector_output.deserialize_query(
            result if result is not None else root
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_cloudwatch._auth._signers.Signer | None:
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
            sigv4_config = capo_cloudwatch._auth._sigv4.build_sigv4_auth_scheme(
                "monitoring", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_cloudwatch._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_cloudwatch.types.put_anomaly_detector_input.PutAnomalyDetectorInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            UseDualStack=options.use_dual_stack,
            UseFIPS=options.use_fips,
            Endpoint=options.endpoint,
            Region=options.region,
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/"
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    pairs: list[tuple[str, str]] = []
    pairs.append(("Action", "PutAnomalyDetector"))
    pairs.append(("Version", "2010-08-01"))
    capo_cloudwatch.types.put_anomaly_detector_input.serialize_query(input_, pairs, "")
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


def put_anomaly_detector(
    options: OperationOptions,
    input_: capo_cloudwatch.types.put_anomaly_detector_input.PutAnomalyDetectorInput,
) -> tuple[
    capo_cloudwatch.types.put_anomaly_detector_output.PutAnomalyDetectorOutput,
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


async def async_put_anomaly_detector(
    options: AsyncOperationOptions,
    input_: capo_cloudwatch.types.put_anomaly_detector_input.PutAnomalyDetectorInput,
) -> tuple[
    capo_cloudwatch.types.put_anomaly_detector_output.PutAnomalyDetectorOutput,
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

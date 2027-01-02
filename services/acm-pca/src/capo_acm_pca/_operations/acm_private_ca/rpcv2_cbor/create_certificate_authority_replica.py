"""Generated from Smithy shape ``com.amazonaws.acmpca#CreateCertificateAuthorityReplica``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_acm_pca._auth._signers
import capo_acm_pca._auth._sigv4
import capo_acm_pca._protocol.eventstream
import capo_acm_pca.errors.conflict_exception
import capo_acm_pca.errors.invalid_args_exception
import capo_acm_pca.errors.invalid_arn_exception
import capo_acm_pca.errors.invalid_state_exception
import capo_acm_pca.errors.invalid_tag_exception
import capo_acm_pca.errors.limit_exceeded_exception
import capo_acm_pca.errors.request_in_progress_exception
import capo_acm_pca.errors.resource_not_found_exception
import capo_acm_pca.types.create_certificate_authority_replica_request
import capo_acm_pca.types.create_certificate_authority_replica_response
import capo_acm_pca.types.replica
import capo_acm_pca.types.tag_list
from capo_acm_pca._protocol import cbor
from capo_acm_pca._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_acm_pca._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_acm_pca.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data, code, message = cbor.parse_error(response)
    match code:
        case "ConflictException":
            raise capo_acm_pca.errors.conflict_exception.ConflictException._from_cbor(
                data, message, response=response
            )
        case "InvalidArgsException":
            raise capo_acm_pca.errors.invalid_args_exception.InvalidArgsException._from_cbor(
                data, message, response=response
            )
        case "InvalidArnException":
            raise capo_acm_pca.errors.invalid_arn_exception.InvalidArnException._from_cbor(
                data, message, response=response
            )
        case "InvalidStateException":
            raise capo_acm_pca.errors.invalid_state_exception.InvalidStateException._from_cbor(
                data, message, response=response
            )
        case "InvalidTagException":
            raise capo_acm_pca.errors.invalid_tag_exception.InvalidTagException._from_cbor(
                data, message, response=response
            )
        case "LimitExceededException":
            raise capo_acm_pca.errors.limit_exceeded_exception.LimitExceededException._from_cbor(
                data, message, response=response
            )
        case "RequestInProgressException":
            raise capo_acm_pca.errors.request_in_progress_exception.RequestInProgressException._from_cbor(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_acm_pca.errors.resource_not_found_exception.ResourceNotFoundException._from_cbor(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_acm_pca.types.create_certificate_authority_replica_response.CreateCertificateAuthorityReplicaResponse:
    out: capo_acm_pca.types.create_certificate_authority_replica_response.CreateCertificateAuthorityReplicaResponse = capo_acm_pca.types.create_certificate_authority_replica_response._deserialize_cbor(
        cbor.loads(response.read())
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_acm_pca.types.create_certificate_authority_replica_response.CreateCertificateAuthorityReplicaResponse:
    out: capo_acm_pca.types.create_certificate_authority_replica_response.CreateCertificateAuthorityReplicaResponse = capo_acm_pca.types.create_certificate_authority_replica_response._deserialize_cbor(
        cbor.loads(await response.aread())
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_acm_pca._auth._signers.Signer | None:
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
            sigv4_config = capo_acm_pca._auth._sigv4.build_sigv4_auth_scheme(
                "acm-pca", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_acm_pca._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_acm_pca.types.create_certificate_authority_replica_request.CreateCertificateAuthorityReplicaRequest,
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
        + "/service/ACMPrivateCA/operation/CreateCertificateAuthorityReplica"
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    headers["smithy-protocol"] = "rpc-v2-cbor"
    headers["accept"] = "application/cbor"
    body: bytes | None = cbor.dumps(
        capo_acm_pca.types.create_certificate_authority_replica_request._serialize_cbor(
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


def create_certificate_authority_replica(
    options: OperationOptions,
    input_: capo_acm_pca.types.create_certificate_authority_replica_request.CreateCertificateAuthorityReplicaRequest,
) -> tuple[
    capo_acm_pca.types.create_certificate_authority_replica_response.CreateCertificateAuthorityReplicaResponse,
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


async def async_create_certificate_authority_replica(
    options: AsyncOperationOptions,
    input_: capo_acm_pca.types.create_certificate_authority_replica_request.CreateCertificateAuthorityReplicaRequest,
) -> tuple[
    capo_acm_pca.types.create_certificate_authority_replica_response.CreateCertificateAuthorityReplicaResponse,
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

"""Generated from Smithy shape ``com.amazonaws.neptunegraph#RestoreGraphFromSnapshot``."""

from __future__ import annotations

import json
from typing import Any
from urllib.parse import quote

import zapros
from typing_extensions import Never

import capo_neptune_graph._auth._signers
import capo_neptune_graph._auth._sigv4
import capo_neptune_graph._protocol.eventstream
import capo_neptune_graph.errors.conflict_exception
import capo_neptune_graph.errors.internal_server_exception
import capo_neptune_graph.errors.resource_not_found_exception
import capo_neptune_graph.errors.service_quota_exceeded_exception
import capo_neptune_graph.errors.throttling_exception
import capo_neptune_graph.errors.validation_exception
import capo_neptune_graph.types.compute_configuration
import capo_neptune_graph.types.graph_status
import capo_neptune_graph.types.restore_graph_from_snapshot_input
import capo_neptune_graph.types.restore_graph_from_snapshot_output
import capo_neptune_graph.types.tag_map
import capo_neptune_graph.types.vector_search_configuration
from capo_neptune_graph._protocol.errors import parse_error_metadata_json
from capo_neptune_graph._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_neptune_graph._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_neptune_graph.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "ConflictException":
            raise capo_neptune_graph.errors.conflict_exception.ConflictException._from_json(
                data, message, response=response
            )
        case "InternalServerException":
            raise capo_neptune_graph.errors.internal_server_exception.InternalServerException._from_json(
                data, message, response=response
            )
        case "ResourceNotFoundException":
            raise capo_neptune_graph.errors.resource_not_found_exception.ResourceNotFoundException._from_json(
                data, message, response=response
            )
        case "ServiceQuotaExceededException":
            raise capo_neptune_graph.errors.service_quota_exceeded_exception.ServiceQuotaExceededException._from_json(
                data, message, response=response
            )
        case "ThrottlingException":
            raise capo_neptune_graph.errors.throttling_exception.ThrottlingException._from_json(
                data, message, response=response
            )
        case "ValidationException":
            raise capo_neptune_graph.errors.validation_exception.ValidationException._from_json(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_neptune_graph.types.restore_graph_from_snapshot_output.RestoreGraphFromSnapshotOutput:
    out: capo_neptune_graph.types.restore_graph_from_snapshot_output.RestoreGraphFromSnapshotOutput = capo_neptune_graph.types.restore_graph_from_snapshot_output._deserialize_json(
        json.loads(response.read() or b"{}")
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_neptune_graph.types.restore_graph_from_snapshot_output.RestoreGraphFromSnapshotOutput:
    out: capo_neptune_graph.types.restore_graph_from_snapshot_output.RestoreGraphFromSnapshotOutput = capo_neptune_graph.types.restore_graph_from_snapshot_output._deserialize_json(
        json.loads(await response.aread() or b"{}")
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_neptune_graph._auth._signers.Signer | None:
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
            sigv4_config = capo_neptune_graph._auth._sigv4.build_sigv4_auth_scheme(
                "neptune-graph", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_neptune_graph._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_neptune_graph.types.restore_graph_from_snapshot_input.RestoreGraphFromSnapshotInput,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseFIPS=options.use_fips,
            UseDualStack=options.use_dual_stack,
            Endpoint=options.endpoint,
            ApiType="ControlPlane",
        )
    )  # noqa: F841
    url = endpoint.url.rstrip("/") + "/snapshots/{snapshotIdentifier}/restore"
    url = url.replace(
        "{snapshotIdentifier}", quote(input_["snapshot_identifier"], safe="")
    )
    params: list[tuple[str, str]] = []
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    body: bytes | None = json.dumps(
        capo_neptune_graph.types.restore_graph_from_snapshot_input._serialize_json(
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
        normalized_url, "POST", headers=headers, body=body, context={"signer": signer}
    )


def restore_graph_from_snapshot(
    options: OperationOptions,
    input_: capo_neptune_graph.types.restore_graph_from_snapshot_input.RestoreGraphFromSnapshotInput,
) -> tuple[
    capo_neptune_graph.types.restore_graph_from_snapshot_output.RestoreGraphFromSnapshotOutput,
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


async def async_restore_graph_from_snapshot(
    options: AsyncOperationOptions,
    input_: capo_neptune_graph.types.restore_graph_from_snapshot_input.RestoreGraphFromSnapshotInput,
) -> tuple[
    capo_neptune_graph.types.restore_graph_from_snapshot_output.RestoreGraphFromSnapshotOutput,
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

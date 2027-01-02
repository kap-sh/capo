"""Generated from Smithy shape ``com.amazonaws.codecommit#UntagResource``."""

from __future__ import annotations

import json
from typing import Any

import zapros
from typing_extensions import Never

import capo_codecommit._auth._signers
import capo_codecommit._auth._sigv4
import capo_codecommit._protocol.eventstream
import capo_codecommit.errors.invalid_repository_name_exception
import capo_codecommit.errors.invalid_resource_arn_exception
import capo_codecommit.errors.invalid_system_tag_usage_exception
import capo_codecommit.errors.invalid_tag_keys_list_exception
import capo_codecommit.errors.repository_does_not_exist_exception
import capo_codecommit.errors.resource_arn_required_exception
import capo_codecommit.errors.tag_keys_list_required_exception
import capo_codecommit.errors.tag_policy_exception
import capo_codecommit.errors.too_many_tags_exception
import capo_codecommit.types.tag_keys_list
import capo_codecommit.types.untag_resource_input
from capo_codecommit._protocol.errors import parse_error_metadata_json
from capo_codecommit._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_codecommit._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_codecommit.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    data = json.loads(response.read() or b"{}")
    code, message = parse_error_metadata_json(response, data)
    match code:
        case "InvalidRepositoryNameException":
            raise capo_codecommit.errors.invalid_repository_name_exception.InvalidRepositoryNameException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidResourceArnException":
            raise capo_codecommit.errors.invalid_resource_arn_exception.InvalidResourceArnException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidSystemTagUsageException":
            raise capo_codecommit.errors.invalid_system_tag_usage_exception.InvalidSystemTagUsageException._from_aws_json_1_1(
                data, message, response=response
            )
        case "InvalidTagKeysListException":
            raise capo_codecommit.errors.invalid_tag_keys_list_exception.InvalidTagKeysListException._from_aws_json_1_1(
                data, message, response=response
            )
        case "RepositoryDoesNotExistException":
            raise capo_codecommit.errors.repository_does_not_exist_exception.RepositoryDoesNotExistException._from_aws_json_1_1(
                data, message, response=response
            )
        case "ResourceArnRequiredException":
            raise capo_codecommit.errors.resource_arn_required_exception.ResourceArnRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TagKeysListRequiredException":
            raise capo_codecommit.errors.tag_keys_list_required_exception.TagKeysListRequiredException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TagPolicyException":
            raise capo_codecommit.errors.tag_policy_exception.TagPolicyException._from_aws_json_1_1(
                data, message, response=response
            )
        case "TooManyTagsException":
            raise capo_codecommit.errors.too_many_tags_exception.TooManyTagsException._from_aws_json_1_1(
                data, message, response=response
            )
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_codecommit._auth._signers.Signer | None:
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
            sigv4_config = capo_codecommit._auth._sigv4.build_sigv4_auth_scheme(
                "codecommit", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_codecommit._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_codecommit.types.untag_resource_input.UntagResourceInput,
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
    headers["X-Amz-Target"] = "CodeCommit_20150413.UntagResource"
    body: bytes | None = json.dumps(
        capo_codecommit.types.untag_resource_input._serialize_aws_json_1_1(input_),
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


def untag_resource(
    options: OperationOptions,
    input_: capo_codecommit.types.untag_resource_input.UntagResourceInput,
) -> tuple[None, zapros.Response]:
    response = options.client.handler.handle(build_request(options, input_))
    try:
        if response.status >= 300:
            response.read()
            raise_error(response, handle_error)
        return None, response
    except BaseException:
        response.close()
        raise


async def async_untag_resource(
    options: AsyncOperationOptions,
    input_: capo_codecommit.types.untag_resource_input.UntagResourceInput,
) -> tuple[None, zapros.Response]:
    response = await options.client.handler.ahandle(build_request(options, input_))
    try:
        if response.status >= 300:
            await response.aread()
            raise_error(response, handle_error)
        return None, response
    except BaseException:
        await response.aclose()
        raise

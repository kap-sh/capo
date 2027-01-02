"""Generated from Smithy shape ``com.amazonaws.s3control#GetDataAccess``."""

from __future__ import annotations

from typing import Any

import zapros
from typing_extensions import Never

import capo_s3_control._auth._signers
import capo_s3_control._auth._sigv4
import capo_s3_control._content_md5
import capo_s3_control._protocol.eventstream
import capo_s3_control.types.credentials
import capo_s3_control.types.get_data_access_request
import capo_s3_control.types.get_data_access_result
import capo_s3_control.types.grantee
import capo_s3_control.types.instance_scope
import capo_s3_control.types.permission
import capo_s3_control.types.privilege
import capo_s3_control.types.s3_prefix_type
from capo_s3_control._protocol.xml import (
    fromstring,
    parse_error_metadata,
)
from capo_s3_control._rule_engine._endpoint_rule_set import EndpointParams, resolve
from capo_s3_control._services._pipeline import (
    AsyncOperationOptions,
    OperationOptions,
    raise_error,
)
from capo_s3_control.errors import UnknownServiceError


def handle_error(response: zapros.Response) -> Never:
    body = response.read()
    if not body:
        raise UnknownServiceError(code=None, message=None, response=response)
    root = fromstring(body)
    code, message = parse_error_metadata(root)
    match code:
        case _:
            raise UnknownServiceError(code=code, message=message, response=response)


def handle_response(
    response: zapros.Response,
) -> capo_s3_control.types.get_data_access_result.GetDataAccessResult:
    out: capo_s3_control.types.get_data_access_result.GetDataAccessResult = (
        capo_s3_control.types.get_data_access_result._deserialize_xml(
            fromstring(response.read())
        )
    )
    return out


async def async_handle_response(
    response: zapros.Response,
) -> capo_s3_control.types.get_data_access_result.GetDataAccessResult:
    out: capo_s3_control.types.get_data_access_result.GetDataAccessResult = (
        capo_s3_control.types.get_data_access_result._deserialize_xml(
            fromstring(await response.aread())
        )
    )
    return out


def get_signer(
    options: AsyncOperationOptions | OperationOptions,
    auth_schemes: list[dict[str, Any]] | None = None,
) -> capo_s3_control._auth._signers.Signer | None:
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
            sigv4_config = capo_s3_control._auth._sigv4.build_sigv4_auth_scheme(
                "s3", options.region, endpoint_scheme
            )
            if sigv4_config is not None:
                return capo_s3_control._auth._signers.SigV4Signer(
                    options.credentials_provider, auth_scheme=sigv4_config
                )
    raise RuntimeError("Auth was not resolved")


def build_request(
    options: OperationOptions | AsyncOperationOptions,
    input_: capo_s3_control.types.get_data_access_request.GetDataAccessRequest,
) -> zapros.Request:
    endpoint = resolve(
        EndpointParams(
            Region=options.region,
            UseFIPS=options.use_fips,
            UseDualStack=options.use_dual_stack,
            Endpoint=options.endpoint,
            AccountId=input_.get("account_id"),
            RequiresAccountId=True,
            OutpostId=options.outpost_id,
            Bucket=options.bucket,
            AccessPointName=options.access_point_name,
            UseArnRegion=options.use_arn_region,
            ResourceArn=options.resource_arn,
            UseS3ExpressControlEndpoint=options.use_s3_express_control_endpoint,
        )
    )  # noqa: F841
    import capo_s3_control.types.instance_scope
    import capo_s3_control.types.permission
    import capo_s3_control.types.privilege
    import capo_s3_control.types.s3_prefix_type

    url = endpoint.url.rstrip("/") + "/v20180820/accessgrantsinstance/dataaccess"
    params: list[tuple[str, str]] = []
    if "target" in input_:
        params.append(("target", input_["target"]))
    if "permission" in input_:
        params.append(
            (
                "permission",
                capo_s3_control.types.permission._to_xml_text(input_["permission"]),
            )
        )
    if "duration_seconds" in input_:
        params.append(("durationSeconds", str(input_["duration_seconds"])))
    if "privilege" in input_:
        params.append(
            (
                "privilege",
                capo_s3_control.types.privilege._to_xml_text(input_["privilege"]),
            )
        )
    if "target_type" in input_:
        params.append(
            (
                "targetType",
                capo_s3_control.types.s3_prefix_type._to_xml_text(
                    input_["target_type"]
                ),
            )
        )
    if "audit_context" in input_:
        params.append(("auditContext", input_["audit_context"]))
    if "instance_scope" in input_:
        params.append(
            (
                "instanceScope",
                capo_s3_control.types.instance_scope._to_xml_text(
                    input_["instance_scope"]
                ),
            )
        )
    headers: dict[str, str] = {k: ", ".join(v) for k, v in endpoint.headers.items()}
    if "account_id" in input_:
        headers["x-amz-account-id"] = input_["account_id"]
    body: bytes | None = None
    capo_s3_control._content_md5.set_content_md5(headers, body)
    signer = (
        None
        if options.anonymous
        else get_signer(options, auth_schemes=endpoint.properties.get("authSchemes"))
    )
    normalized_url = zapros.URL(url)
    for k, v in params:
        normalized_url.search_params.append(k, v)
    return zapros.Request(
        normalized_url, "GET", headers=headers, body=body, context={"signer": signer}
    )


def get_data_access(
    options: OperationOptions,
    input_: capo_s3_control.types.get_data_access_request.GetDataAccessRequest,
) -> tuple[
    capo_s3_control.types.get_data_access_result.GetDataAccessResult, zapros.Response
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


async def async_get_data_access(
    options: AsyncOperationOptions,
    input_: capo_s3_control.types.get_data_access_request.GetDataAccessRequest,
) -> tuple[
    capo_s3_control.types.get_data_access_result.GetDataAccessResult, zapros.Response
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

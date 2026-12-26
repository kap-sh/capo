from __future__ import annotations

from typing import Any

from ._aws_functions import aws_parse_arn
from ._aws_partition import aws_partition
from ._endpoint_runtime import (
    Endpoint,
    EndpointError,
    get_attr,
    interpolate,
    is_valid_host_label,
    parse_url,
    string_equals,
    substring,
)


class EndpointParams:
    def __init__(
        self,
        *,
        UseDualStack: bool | None = None,
        UseFIPS: bool | None = None,
        Endpoint: str | None = None,
        Region: str | None = None,
        IsPutRowsEndpoint: bool | None = None,
        TableResourceArn: str | None = None,
    ):
        self.UseDualStack = UseDualStack if UseDualStack is not None else False
        self.UseFIPS = UseFIPS if UseFIPS is not None else False
        self.Endpoint = Endpoint if Endpoint is not None else None
        self.Region = Region if Region is not None else None
        self.IsPutRowsEndpoint = (
            IsPutRowsEndpoint if IsPutRowsEndpoint is not None else None
        )
        self.TableResourceArn = (
            TableResourceArn if TableResourceArn is not None else None
        )


def resolve(p: EndpointParams) -> Endpoint:  # type: ignore
    """Resolve endpoint from parameters using generated ruleset."""
    _locals: dict[str, Any] = {}
    if p.Endpoint is not None:
        if p.IsPutRowsEndpoint is not None:
            if p.IsPutRowsEndpoint is True:
                _locals["ParsedEndpoint"] = parse_url(p.Endpoint)
                if _locals["ParsedEndpoint"] is not None:
                    _locals["OverrideAuthorityPrefix"] = substring(
                        get_attr(
                            _locals["ParsedEndpoint"],
                            interpolate("authority", p, _locals),
                        ),
                        0,
                        8,
                        False,
                    )
                    if _locals["OverrideAuthorityPrefix"] is not None:
                        if string_equals(
                            _locals["OverrideAuthorityPrefix"],
                            interpolate("putrows.", p, _locals),
                        ):
                            if p.TableResourceArn is not None:
                                _locals["ParsedTableResourceArn"] = aws_parse_arn(
                                    p.TableResourceArn
                                )
                                if _locals["ParsedTableResourceArn"] is not None:
                                    if string_equals(
                                        get_attr(
                                            _locals["ParsedTableResourceArn"],
                                            interpolate("service", p, _locals),
                                        ),
                                        interpolate("s3tables", p, _locals),
                                    ):
                                        _locals["TableResourceAccountId"] = get_attr(
                                            _locals["ParsedTableResourceArn"],
                                            interpolate("accountId", p, _locals),
                                        )
                                        if (
                                            _locals["TableResourceAccountId"]
                                            is not None
                                        ):
                                            if is_valid_host_label(
                                                _locals["TableResourceAccountId"], False
                                            ):
                                                return Endpoint(
                                                    url=interpolate(
                                                        "{ParsedEndpoint#scheme}://{TableResourceAccountId}.{ParsedEndpoint#authority}{ParsedEndpoint#path}",
                                                        p,
                                                        _locals,
                                                    ),
                                                    properties={},
                                                    headers={},
                                                )
                            raise EndpointError(
                                interpolate(
                                    "The S3 Tables PutRows data-plane endpoint requires an s3tables ARN with a valid account ID",
                                    p,
                                    _locals,
                                )
                            )
    _locals: dict[str, Any] = {}
    if not (p.Endpoint is not None):
        if p.IsPutRowsEndpoint is not None:
            if p.IsPutRowsEndpoint is True:
                if p.Region is not None:
                    _locals["PartitionResult"] = aws_partition(p.Region)
                    if _locals["PartitionResult"] is not None:
                        if p.TableResourceArn is not None:
                            _locals["ParsedTableResourceArn"] = aws_parse_arn(
                                p.TableResourceArn
                            )
                            if _locals["ParsedTableResourceArn"] is not None:
                                if string_equals(
                                    get_attr(
                                        _locals["ParsedTableResourceArn"],
                                        interpolate("service", p, _locals),
                                    ),
                                    interpolate("s3tables", p, _locals),
                                ):
                                    _locals["TableResourceAccountId"] = get_attr(
                                        _locals["ParsedTableResourceArn"],
                                        interpolate("accountId", p, _locals),
                                    )
                                    if _locals["TableResourceAccountId"] is not None:
                                        if is_valid_host_label(
                                            _locals["TableResourceAccountId"], False
                                        ):
                                            if not (
                                                string_equals(
                                                    get_attr(
                                                        _locals[
                                                            "ParsedTableResourceArn"
                                                        ],
                                                        interpolate(
                                                            "partition", p, _locals
                                                        ),
                                                    ),
                                                    get_attr(
                                                        _locals["PartitionResult"],
                                                        interpolate("name", p, _locals),
                                                    ),
                                                )
                                            ):
                                                raise EndpointError(
                                                    interpolate(
                                                        "The addressed ARN is in partition {ParsedTableResourceArn#partition} but the client resolves to {PartitionResult#name}",
                                                        p,
                                                        _locals,
                                                    )
                                                )
                                            if not (
                                                string_equals(
                                                    get_attr(
                                                        _locals[
                                                            "ParsedTableResourceArn"
                                                        ],
                                                        interpolate(
                                                            "region", p, _locals
                                                        ),
                                                    ),
                                                    interpolate("{Region}", p, _locals),
                                                )
                                            ):
                                                raise EndpointError(
                                                    interpolate(
                                                        "The addressed ARN is in region {ParsedTableResourceArn#region} but the client is configured for {Region}",
                                                        p,
                                                        _locals,
                                                    )
                                                )
                                            if p.UseFIPS is True:
                                                return Endpoint(
                                                    url=interpolate(
                                                        "https://{TableResourceAccountId}.putrows.s3tables-data-fips.{Region}.{PartitionResult#dualStackDnsSuffix}",
                                                        p,
                                                        _locals,
                                                    ),
                                                    properties={
                                                        "authSchemes": [
                                                            {
                                                                "name": interpolate(
                                                                    "sigv4", p, _locals
                                                                ),
                                                                "signingName": interpolate(
                                                                    "s3tables",
                                                                    p,
                                                                    _locals,
                                                                ),
                                                                "signingRegion": interpolate(
                                                                    "{Region}",
                                                                    p,
                                                                    _locals,
                                                                ),
                                                            }
                                                        ]
                                                    },
                                                    headers={},
                                                )
                                            return Endpoint(
                                                url=interpolate(
                                                    "https://{TableResourceAccountId}.putrows.s3tables-data.{Region}.{PartitionResult#dualStackDnsSuffix}",
                                                    p,
                                                    _locals,
                                                ),
                                                properties={
                                                    "authSchemes": [
                                                        {
                                                            "name": interpolate(
                                                                "sigv4", p, _locals
                                                            ),
                                                            "signingName": interpolate(
                                                                "s3tables", p, _locals
                                                            ),
                                                            "signingRegion": interpolate(
                                                                "{Region}", p, _locals
                                                            ),
                                                        }
                                                    ]
                                                },
                                                headers={},
                                            )
                        raise EndpointError(
                            interpolate(
                                "The S3 Tables PutRows data-plane endpoint requires an s3tables ARN with a valid account ID",
                                p,
                                _locals,
                            )
                        )
    _locals: dict[str, Any] = {}
    if p.Endpoint is not None:
        if p.UseFIPS is True:
            raise EndpointError(
                interpolate(
                    "Invalid Configuration: FIPS and custom endpoint are not supported",
                    p,
                    _locals,
                )
            )
        if p.UseDualStack is True:
            raise EndpointError(
                interpolate(
                    "Invalid Configuration: Dualstack and custom endpoint are not supported",
                    p,
                    _locals,
                )
            )
        return Endpoint(url=p.Endpoint, properties={}, headers={})
    _locals: dict[str, Any] = {}
    if p.Region is not None:
        _locals["PartitionResult"] = aws_partition(p.Region)
        if _locals["PartitionResult"] is not None:
            if p.UseFIPS is True:
                if p.UseDualStack is True:
                    if True is get_attr(
                        _locals["PartitionResult"],
                        interpolate("supportsFIPS", p, _locals),
                    ):
                        if True is get_attr(
                            _locals["PartitionResult"],
                            interpolate("supportsDualStack", p, _locals),
                        ):
                            return Endpoint(
                                url=interpolate(
                                    "https://s3tables-fips.{Region}.{PartitionResult#dualStackDnsSuffix}",
                                    p,
                                    _locals,
                                ),
                                properties={},
                                headers={},
                            )
                    raise EndpointError(
                        interpolate(
                            "FIPS and DualStack are enabled, but this partition does not support one or both",
                            p,
                            _locals,
                        )
                    )
            if p.UseFIPS is True:
                if p.UseDualStack is False:
                    if (
                        get_attr(
                            _locals["PartitionResult"],
                            interpolate("supportsFIPS", p, _locals),
                        )
                        is True
                    ):
                        return Endpoint(
                            url=interpolate(
                                "https://s3tables-fips.{Region}.{PartitionResult#dnsSuffix}",
                                p,
                                _locals,
                            ),
                            properties={},
                            headers={},
                        )
                    raise EndpointError(
                        interpolate(
                            "FIPS is enabled but this partition does not support FIPS",
                            p,
                            _locals,
                        )
                    )
            if p.UseFIPS is False:
                if p.UseDualStack is True:
                    if True is get_attr(
                        _locals["PartitionResult"],
                        interpolate("supportsDualStack", p, _locals),
                    ):
                        return Endpoint(
                            url=interpolate(
                                "https://s3tables.{Region}.{PartitionResult#dualStackDnsSuffix}",
                                p,
                                _locals,
                            ),
                            properties={},
                            headers={},
                        )
                    raise EndpointError(
                        interpolate(
                            "DualStack is enabled but this partition does not support DualStack",
                            p,
                            _locals,
                        )
                    )
            return Endpoint(
                url=interpolate(
                    "https://s3tables.{Region}.{PartitionResult#dnsSuffix}", p, _locals
                ),
                properties={},
                headers={},
            )
    raise EndpointError(
        interpolate("Invalid Configuration: Missing Region", p, _locals)
    )
    raise EndpointError("No endpoint rules matched")

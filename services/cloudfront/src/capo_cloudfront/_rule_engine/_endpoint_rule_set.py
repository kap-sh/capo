from __future__ import annotations

from typing import Any

from ._aws_partition import aws_partition
from ._endpoint_runtime import (
    Endpoint,
    EndpointError,
    get_attr,
    interpolate,
    string_equals,
)


class EndpointParams:
    def __init__(
        self,
        *,
        UseDualStack: bool | None = None,
        UseFIPS: bool | None = None,
        Endpoint: str | None = None,
        Region: str | None = None,
    ):
        self.UseDualStack = UseDualStack if UseDualStack is not None else False
        self.UseFIPS = UseFIPS if UseFIPS is not None else False
        self.Endpoint = Endpoint if Endpoint is not None else None
        self.Region = Region if Region is not None else None


def resolve(p: EndpointParams) -> Endpoint:  # type: ignore
    """Resolve endpoint from parameters using generated ruleset."""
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
            if string_equals(
                get_attr(_locals["PartitionResult"], interpolate("name", p, _locals)),
                interpolate("aws", p, _locals),
            ):
                if p.UseFIPS is False:
                    if p.UseDualStack is True:
                        return Endpoint(
                            url=interpolate(
                                "https://cloudfront.global.api.aws", p, _locals
                            ),
                            properties={
                                "authSchemes": [
                                    {
                                        "name": interpolate("sigv4", p, _locals),
                                        "signingRegion": interpolate(
                                            "us-east-1", p, _locals
                                        ),
                                    }
                                ]
                            },
                            headers={},
                        )
            if string_equals(
                get_attr(_locals["PartitionResult"], interpolate("name", p, _locals)),
                interpolate("aws", p, _locals),
            ):
                if p.UseFIPS is True:
                    if p.UseDualStack is True:
                        return Endpoint(
                            url=interpolate(
                                "https://cloudfront-fips.global.api.aws", p, _locals
                            ),
                            properties={
                                "authSchemes": [
                                    {
                                        "name": interpolate("sigv4", p, _locals),
                                        "signingRegion": interpolate(
                                            "us-east-1", p, _locals
                                        ),
                                    }
                                ]
                            },
                            headers={},
                        )
            if string_equals(
                get_attr(_locals["PartitionResult"], interpolate("name", p, _locals)),
                interpolate("aws-cn", p, _locals),
            ):
                if p.UseFIPS is False:
                    if p.UseDualStack is False:
                        return Endpoint(
                            url=interpolate(
                                "https://cloudfront.cn-northwest-1.amazonaws.com.cn",
                                p,
                                _locals,
                            ),
                            properties={
                                "authSchemes": [
                                    {
                                        "name": interpolate("sigv4", p, _locals),
                                        "signingRegion": interpolate(
                                            "cn-northwest-1", p, _locals
                                        ),
                                    }
                                ]
                            },
                            headers={},
                        )
            if string_equals(
                get_attr(_locals["PartitionResult"], interpolate("name", p, _locals)),
                interpolate("aws-cn", p, _locals),
            ):
                if p.UseFIPS is True:
                    if p.UseDualStack is False:
                        return Endpoint(
                            url=interpolate(
                                "https://cloudfront-fips.cn-northwest-1.amazonaws.com.cn",
                                p,
                                _locals,
                            ),
                            properties={
                                "authSchemes": [
                                    {
                                        "name": interpolate("sigv4", p, _locals),
                                        "signingRegion": interpolate(
                                            "cn-northwest-1", p, _locals
                                        ),
                                    }
                                ]
                            },
                            headers={},
                        )
            if string_equals(
                get_attr(_locals["PartitionResult"], interpolate("name", p, _locals)),
                interpolate("aws-eusc", p, _locals),
            ):
                if p.UseFIPS is False:
                    if p.UseDualStack is False:
                        return Endpoint(
                            url=interpolate(
                                "https://cloudfront.amazonaws.eu", p, _locals
                            ),
                            properties={
                                "authSchemes": [
                                    {
                                        "name": interpolate("sigv4", p, _locals),
                                        "signingRegion": interpolate(
                                            "eusc-de-east-1", p, _locals
                                        ),
                                    }
                                ]
                            },
                            headers={},
                        )
            if string_equals(
                get_attr(_locals["PartitionResult"], interpolate("name", p, _locals)),
                interpolate("aws-eusc", p, _locals),
            ):
                if p.UseFIPS is False:
                    if p.UseDualStack is True:
                        return Endpoint(
                            url=interpolate(
                                "https://cloudfront.global.api.amazonwebservices.eu",
                                p,
                                _locals,
                            ),
                            properties={
                                "authSchemes": [
                                    {
                                        "name": interpolate("sigv4", p, _locals),
                                        "signingRegion": interpolate(
                                            "eusc-de-east-1", p, _locals
                                        ),
                                    }
                                ]
                            },
                            headers={},
                        )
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
                                    "https://cloudfront-fips.{PartitionResult#dualStackDnsSuffix}",
                                    p,
                                    _locals,
                                ),
                                properties={
                                    "authSchemes": [
                                        {
                                            "name": interpolate("sigv4", p, _locals),
                                            "signingRegion": interpolate(
                                                "{PartitionResult#implicitGlobalRegion}",
                                                p,
                                                _locals,
                                            ),
                                        }
                                    ]
                                },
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
                                "https://cloudfront-fips.{PartitionResult#dnsSuffix}",
                                p,
                                _locals,
                            ),
                            properties={
                                "authSchemes": [
                                    {
                                        "name": interpolate("sigv4", p, _locals),
                                        "signingRegion": interpolate(
                                            "{PartitionResult#implicitGlobalRegion}",
                                            p,
                                            _locals,
                                        ),
                                    }
                                ]
                            },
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
                                "https://cloudfront.{PartitionResult#dualStackDnsSuffix}",
                                p,
                                _locals,
                            ),
                            properties={
                                "authSchemes": [
                                    {
                                        "name": interpolate("sigv4", p, _locals),
                                        "signingRegion": interpolate(
                                            "{PartitionResult#implicitGlobalRegion}",
                                            p,
                                            _locals,
                                        ),
                                    }
                                ]
                            },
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
                    "https://cloudfront.{PartitionResult#dnsSuffix}", p, _locals
                ),
                properties={
                    "authSchemes": [
                        {
                            "name": interpolate("sigv4", p, _locals),
                            "signingRegion": interpolate(
                                "{PartitionResult#implicitGlobalRegion}", p, _locals
                            ),
                        }
                    ]
                },
                headers={},
            )
    raise EndpointError(
        interpolate("Invalid Configuration: Missing Region", p, _locals)
    )
    raise EndpointError("No endpoint rules matched")

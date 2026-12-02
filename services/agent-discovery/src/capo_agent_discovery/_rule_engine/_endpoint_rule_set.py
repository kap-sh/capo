from __future__ import annotations

from typing import Any

from ._aws_partition import aws_partition
from ._endpoint_runtime import (
    Endpoint,
    EndpointError,
    interpolate,
    string_equals,
)


class EndpointParams:
    def __init__(
        self,
        *,
        UseFIPS: bool | None = None,
        UseDualStack: bool | None = None,
        Region: str | None = None,
        Endpoint: str | None = None,
    ):
        self.UseFIPS = UseFIPS if UseFIPS is not None else False
        self.UseDualStack = UseDualStack if UseDualStack is not None else False
        self.Region = Region if Region is not None else None
        self.Endpoint = Endpoint if Endpoint is not None else None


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
            if p.UseFIPS is True:
                raise EndpointError(
                    interpolate(
                        "FIPS is enabled but Agent Discovery does not have a FIPS endpoint",
                        p,
                        _locals,
                    )
                )
            if string_equals(p.Region, interpolate("us-east-1", p, _locals)):
                return Endpoint(
                    url=interpolate(
                        "https://agent-discovery.us-east-1.api.aws", p, _locals
                    ),
                    properties={
                        "authSchemes": [
                            {
                                "name": interpolate("sigv4", p, _locals),
                                "signingName": interpolate(
                                    "agent-discovery", p, _locals
                                ),
                                "signingRegion": interpolate("us-east-1", p, _locals),
                            }
                        ]
                    },
                    headers={},
                )
            if string_equals(p.Region, interpolate("eu-west-1", p, _locals)):
                return Endpoint(
                    url=interpolate(
                        "https://agent-discovery.eu-west-1.api.aws", p, _locals
                    ),
                    properties={
                        "authSchemes": [
                            {
                                "name": interpolate("sigv4", p, _locals),
                                "signingName": interpolate(
                                    "agent-discovery", p, _locals
                                ),
                                "signingRegion": interpolate("eu-west-1", p, _locals),
                            }
                        ]
                    },
                    headers={},
                )
            if string_equals(p.Region, interpolate("ap-northeast-1", p, _locals)):
                return Endpoint(
                    url=interpolate(
                        "https://agent-discovery.ap-northeast-1.api.aws", p, _locals
                    ),
                    properties={
                        "authSchemes": [
                            {
                                "name": interpolate("sigv4", p, _locals),
                                "signingName": interpolate(
                                    "agent-discovery", p, _locals
                                ),
                                "signingRegion": interpolate(
                                    "ap-northeast-1", p, _locals
                                ),
                            }
                        ]
                    },
                    headers={},
                )
            if p.UseDualStack is True:
                return Endpoint(
                    url=interpolate(
                        "https://agent-discovery.{Region}.{PartitionResult#dualStackDnsSuffix}",
                        p,
                        _locals,
                    ),
                    properties={},
                    headers={},
                )
            return Endpoint(
                url=interpolate(
                    "https://agent-discovery.{Region}.{PartitionResult#dnsSuffix}",
                    p,
                    _locals,
                ),
                properties={},
                headers={},
            )
    _locals: dict[str, Any] = {}
    raise EndpointError(
        interpolate("Invalid Configuration: Missing Region", p, _locals)
    )
    raise EndpointError("No endpoint rules matched")

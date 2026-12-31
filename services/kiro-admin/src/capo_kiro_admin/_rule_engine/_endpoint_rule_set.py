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
        Region: str | None = None,
        Endpoint: str | None = None,
    ):
        self.UseDualStack = UseDualStack if UseDualStack is not None else False
        self.Region = Region if Region is not None else None
        self.Endpoint = Endpoint if Endpoint is not None else None


def resolve(p: EndpointParams) -> Endpoint:  # type: ignore
    """Resolve endpoint from parameters using generated ruleset."""
    _locals: dict[str, Any] = {}
    if p.Endpoint is not None:
        if p.UseDualStack is True:
            raise EndpointError(
                interpolate(
                    "Invalid Configuration: Dualstack and custom endpoint are not supported",
                    p,
                    _locals,
                )
            )
    _locals: dict[str, Any] = {}
    if p.Endpoint is not None:
        return Endpoint(url=p.Endpoint, properties={}, headers={})
    _locals: dict[str, Any] = {}
    if p.Region is not None:
        _locals["PartitionResult"] = aws_partition(p.Region)
        if _locals["PartitionResult"] is not None:
            if string_equals(
                get_attr(_locals["PartitionResult"], interpolate("name", p, _locals)),
                interpolate("aws-eusc", p, _locals),
            ):
                raise EndpointError(
                    interpolate(
                        "Kiro Admin is not available in the aws-eusc partition",
                        p,
                        _locals,
                    )
                )
    _locals: dict[str, Any] = {}
    if p.Region is not None:
        if p.UseDualStack is True:
            if string_equals(p.Region, interpolate("us-east-1", p, _locals)):
                return Endpoint(
                    url=interpolate(
                        "https://dualstack.management.{Region}.kiro.dev", p, _locals
                    ),
                    properties={},
                    headers={},
                )
            if string_equals(p.Region, interpolate("eu-central-1", p, _locals)):
                return Endpoint(
                    url=interpolate(
                        "https://dualstack.management.{Region}.kiro.dev", p, _locals
                    ),
                    properties={},
                    headers={},
                )
            raise EndpointError(
                interpolate(
                    "DualStack is enabled but is not supported in this Region",
                    p,
                    _locals,
                )
            )
    _locals: dict[str, Any] = {}
    if p.Region is not None:
        return Endpoint(
            url=interpolate("https://management.{Region}.kiro.dev", p, _locals),
            properties={},
            headers={},
        )
    _locals: dict[str, Any] = {}
    raise EndpointError(
        interpolate("Invalid Configuration: Missing Region", p, _locals)
    )
    raise EndpointError("No endpoint rules matched")

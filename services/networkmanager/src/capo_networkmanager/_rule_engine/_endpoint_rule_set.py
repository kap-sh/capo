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
    string_equals,
)


class EndpointParams:
    def __init__(
        self,
        *,
        UseDualStack: bool | None = None,
        UseFIPS: bool | None = None,
        Region: str | None = None,
        Endpoint: str | None = None,
        NetworkAgentRegional: bool | None = None,
        OperationType: str | None = None,
        ResourceARN: str | None = None,
    ):
        self.UseDualStack = UseDualStack if UseDualStack is not None else False
        self.UseFIPS = UseFIPS if UseFIPS is not None else False
        self.Region = Region if Region is not None else None
        self.Endpoint = Endpoint if Endpoint is not None else None
        self.NetworkAgentRegional = (
            NetworkAgentRegional if NetworkAgentRegional is not None else None
        )
        self.OperationType = OperationType if OperationType is not None else None
        self.ResourceARN = ResourceARN if ResourceARN is not None else None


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
            if p.NetworkAgentRegional is not None:
                if p.NetworkAgentRegional is True:
                    if is_valid_host_label(p.Region, False):
                        if p.UseDualStack is True:
                            if p.UseFIPS is True:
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
                                                "https://networkmanager-fips.{Region}.{PartitionResult#dualStackDnsSuffix}",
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
                                                            "networkmanager", p, _locals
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
                                            "DualStack is enabled but this partition does not support DualStack",
                                            p,
                                            _locals,
                                        )
                                    )
                                raise EndpointError(
                                    interpolate(
                                        "FIPS is enabled but this partition does not support FIPS",
                                        p,
                                        _locals,
                                    )
                                )
                        if p.UseDualStack is False:
                            if p.UseFIPS is True:
                                if True is get_attr(
                                    _locals["PartitionResult"],
                                    interpolate("supportsFIPS", p, _locals),
                                ):
                                    return Endpoint(
                                        url=interpolate(
                                            "https://networkmanager-fips.{Region}.{PartitionResult#dnsSuffix}",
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
                                                        "networkmanager", p, _locals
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
                                        "FIPS is enabled but this partition does not support FIPS",
                                        p,
                                        _locals,
                                    )
                                )
                        if p.UseDualStack is True:
                            if p.UseFIPS is False:
                                if True is get_attr(
                                    _locals["PartitionResult"],
                                    interpolate("supportsDualStack", p, _locals),
                                ):
                                    return Endpoint(
                                        url=interpolate(
                                            "https://networkmanager.{Region}.{PartitionResult#dualStackDnsSuffix}",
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
                                                        "networkmanager", p, _locals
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
                                        "DualStack is enabled but this partition does not support DualStack",
                                        p,
                                        _locals,
                                    )
                                )
                        return Endpoint(
                            url=interpolate(
                                "https://networkmanager.{Region}.{PartitionResult#dnsSuffix}",
                                p,
                                _locals,
                            ),
                            properties={
                                "authSchemes": [
                                    {
                                        "name": interpolate("sigv4", p, _locals),
                                        "signingName": interpolate(
                                            "networkmanager", p, _locals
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
                            "Invalid Configuration: Region {Region} is not a valid host label",
                            p,
                            _locals,
                        )
                    )
            if p.OperationType is not None:
                if string_equals(p.OperationType, interpolate("TAGGING", p, _locals)):
                    if p.ResourceARN is not None:
                        _locals["arn"] = aws_parse_arn(p.ResourceARN)
                        if _locals["arn"] is not None:
                            if string_equals(
                                get_attr(
                                    _locals["arn"], interpolate("service", p, _locals)
                                ),
                                interpolate("networkmanager", p, _locals),
                            ):
                                _locals["resourceType"] = get_attr(
                                    _locals["arn"],
                                    interpolate("resourceId[0]", p, _locals),
                                )
                                if _locals["resourceType"] is not None:
                                    if string_equals(
                                        _locals["resourceType"],
                                        interpolate("network-scope", p, _locals),
                                    ):
                                        if is_valid_host_label(p.Region, False):
                                            if p.UseDualStack is True:
                                                if p.UseFIPS is True:
                                                    if True is get_attr(
                                                        _locals["PartitionResult"],
                                                        interpolate(
                                                            "supportsFIPS", p, _locals
                                                        ),
                                                    ):
                                                        if True is get_attr(
                                                            _locals["PartitionResult"],
                                                            interpolate(
                                                                "supportsDualStack",
                                                                p,
                                                                _locals,
                                                            ),
                                                        ):
                                                            return Endpoint(
                                                                url=interpolate(
                                                                    "https://networkmanager-fips.{Region}.{PartitionResult#dualStackDnsSuffix}",
                                                                    p,
                                                                    _locals,
                                                                ),
                                                                properties={
                                                                    "authSchemes": [
                                                                        {
                                                                            "name": interpolate(
                                                                                "sigv4",
                                                                                p,
                                                                                _locals,
                                                                            ),
                                                                            "signingName": interpolate(
                                                                                "networkmanager",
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
                                                        raise EndpointError(
                                                            interpolate(
                                                                "DualStack is enabled but this partition does not support DualStack",
                                                                p,
                                                                _locals,
                                                            )
                                                        )
                                                    raise EndpointError(
                                                        interpolate(
                                                            "FIPS is enabled but this partition does not support FIPS",
                                                            p,
                                                            _locals,
                                                        )
                                                    )
                                            if p.UseDualStack is False:
                                                if p.UseFIPS is True:
                                                    if True is get_attr(
                                                        _locals["PartitionResult"],
                                                        interpolate(
                                                            "supportsFIPS", p, _locals
                                                        ),
                                                    ):
                                                        return Endpoint(
                                                            url=interpolate(
                                                                "https://networkmanager-fips.{Region}.{PartitionResult#dnsSuffix}",
                                                                p,
                                                                _locals,
                                                            ),
                                                            properties={
                                                                "authSchemes": [
                                                                    {
                                                                        "name": interpolate(
                                                                            "sigv4",
                                                                            p,
                                                                            _locals,
                                                                        ),
                                                                        "signingName": interpolate(
                                                                            "networkmanager",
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
                                                    raise EndpointError(
                                                        interpolate(
                                                            "FIPS is enabled but this partition does not support FIPS",
                                                            p,
                                                            _locals,
                                                        )
                                                    )
                                            if p.UseDualStack is True:
                                                if p.UseFIPS is False:
                                                    if True is get_attr(
                                                        _locals["PartitionResult"],
                                                        interpolate(
                                                            "supportsDualStack",
                                                            p,
                                                            _locals,
                                                        ),
                                                    ):
                                                        return Endpoint(
                                                            url=interpolate(
                                                                "https://networkmanager.{Region}.{PartitionResult#dualStackDnsSuffix}",
                                                                p,
                                                                _locals,
                                                            ),
                                                            properties={
                                                                "authSchemes": [
                                                                    {
                                                                        "name": interpolate(
                                                                            "sigv4",
                                                                            p,
                                                                            _locals,
                                                                        ),
                                                                        "signingName": interpolate(
                                                                            "networkmanager",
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
                                                    raise EndpointError(
                                                        interpolate(
                                                            "DualStack is enabled but this partition does not support DualStack",
                                                            p,
                                                            _locals,
                                                        )
                                                    )
                                            return Endpoint(
                                                url=interpolate(
                                                    "https://networkmanager.{Region}.{PartitionResult#dnsSuffix}",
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
                                                                "networkmanager",
                                                                p,
                                                                _locals,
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
                                                "Invalid Configuration: Region {Region} is not a valid host label",
                                                p,
                                                _locals,
                                            )
                                        )
            if not (
                string_equals(
                    get_attr(
                        _locals["PartitionResult"], interpolate("name", p, _locals)
                    ),
                    interpolate("aws-us-gov", p, _locals),
                )
            ):
                if not (
                    string_equals(
                        get_attr(
                            _locals["PartitionResult"], interpolate("name", p, _locals)
                        ),
                        interpolate("aws", p, _locals),
                    )
                ):
                    if p.UseDualStack is True:
                        if p.UseFIPS is True:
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
                                            "https://networkmanager-fips.{PartitionResult#implicitGlobalRegion}.{PartitionResult#dualStackDnsSuffix}",
                                            p,
                                            _locals,
                                        ),
                                        properties={
                                            "authSchemes": [
                                                {
                                                    "name": interpolate(
                                                        "sigv4", p, _locals
                                                    ),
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
                            raise EndpointError(
                                interpolate(
                                    "FIPS is enabled but this partition does not support FIPS",
                                    p,
                                    _locals,
                                )
                            )
                    if p.UseDualStack is False:
                        if p.UseFIPS is True:
                            if True is get_attr(
                                _locals["PartitionResult"],
                                interpolate("supportsFIPS", p, _locals),
                            ):
                                return Endpoint(
                                    url=interpolate(
                                        "https://networkmanager-fips.{PartitionResult#implicitGlobalRegion}.{PartitionResult#dnsSuffix}",
                                        p,
                                        _locals,
                                    ),
                                    properties={
                                        "authSchemes": [
                                            {
                                                "name": interpolate(
                                                    "sigv4", p, _locals
                                                ),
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
                    if p.UseDualStack is True:
                        if p.UseFIPS is False:
                            if True is get_attr(
                                _locals["PartitionResult"],
                                interpolate("supportsDualStack", p, _locals),
                            ):
                                return Endpoint(
                                    url=interpolate(
                                        "https://networkmanager.{PartitionResult#implicitGlobalRegion}.{PartitionResult#dualStackDnsSuffix}",
                                        p,
                                        _locals,
                                    ),
                                    properties={
                                        "authSchemes": [
                                            {
                                                "name": interpolate(
                                                    "sigv4", p, _locals
                                                ),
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
                            "https://networkmanager.{PartitionResult#implicitGlobalRegion}.{PartitionResult#dnsSuffix}",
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
            if string_equals(
                get_attr(_locals["PartitionResult"], interpolate("name", p, _locals)),
                interpolate("aws-us-gov", p, _locals),
            ):
                if p.UseDualStack is True:
                    if p.UseFIPS is True:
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
                                        "https://networkmanager.us-gov-west-1.{PartitionResult#dualStackDnsSuffix}",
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
                                                    "networkmanager", p, _locals
                                                ),
                                                "signingRegion": interpolate(
                                                    "us-gov-west-1", p, _locals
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
                        raise EndpointError(
                            interpolate(
                                "FIPS is enabled but this partition does not support FIPS",
                                p,
                                _locals,
                            )
                        )
                if p.UseDualStack is True:
                    if p.UseFIPS is False:
                        if True is get_attr(
                            _locals["PartitionResult"],
                            interpolate("supportsDualStack", p, _locals),
                        ):
                            return Endpoint(
                                url=interpolate(
                                    "https://networkmanager.us-gov-west-1.{PartitionResult#dualStackDnsSuffix}",
                                    p,
                                    _locals,
                                ),
                                properties={
                                    "authSchemes": [
                                        {
                                            "name": interpolate("sigv4", p, _locals),
                                            "signingName": interpolate(
                                                "networkmanager", p, _locals
                                            ),
                                            "signingRegion": interpolate(
                                                "us-gov-west-1", p, _locals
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
                if p.UseDualStack is False:
                    if p.UseFIPS is True:
                        if True is get_attr(
                            _locals["PartitionResult"],
                            interpolate("supportsFIPS", p, _locals),
                        ):
                            return Endpoint(
                                url=interpolate(
                                    "https://networkmanager.us-gov-west-1.{PartitionResult#dnsSuffix}",
                                    p,
                                    _locals,
                                ),
                                properties={
                                    "authSchemes": [
                                        {
                                            "name": interpolate("sigv4", p, _locals),
                                            "signingName": interpolate(
                                                "networkmanager", p, _locals
                                            ),
                                            "signingRegion": interpolate(
                                                "us-gov-west-1", p, _locals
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
                return Endpoint(
                    url=interpolate(
                        "https://networkmanager.us-gov-west-1.{PartitionResult#dnsSuffix}",
                        p,
                        _locals,
                    ),
                    properties={
                        "authSchemes": [
                            {
                                "name": interpolate("sigv4", p, _locals),
                                "signingName": interpolate(
                                    "networkmanager", p, _locals
                                ),
                                "signingRegion": interpolate(
                                    "us-gov-west-1", p, _locals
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
                if p.UseDualStack is True:
                    if p.UseFIPS is True:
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
                                        "https://networkmanager-fips.us-west-2.{PartitionResult#dualStackDnsSuffix}",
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
                                                    "networkmanager", p, _locals
                                                ),
                                                "signingRegion": interpolate(
                                                    "us-west-2", p, _locals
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
                        raise EndpointError(
                            interpolate(
                                "FIPS is enabled but this partition does not support FIPS",
                                p,
                                _locals,
                            )
                        )
                if p.UseDualStack is True:
                    if p.UseFIPS is False:
                        if True is get_attr(
                            _locals["PartitionResult"],
                            interpolate("supportsDualStack", p, _locals),
                        ):
                            return Endpoint(
                                url=interpolate(
                                    "https://networkmanager.us-west-2.{PartitionResult#dualStackDnsSuffix}",
                                    p,
                                    _locals,
                                ),
                                properties={
                                    "authSchemes": [
                                        {
                                            "name": interpolate("sigv4", p, _locals),
                                            "signingName": interpolate(
                                                "networkmanager", p, _locals
                                            ),
                                            "signingRegion": interpolate(
                                                "us-west-2", p, _locals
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
                if p.UseDualStack is False:
                    if p.UseFIPS is True:
                        if True is get_attr(
                            _locals["PartitionResult"],
                            interpolate("supportsFIPS", p, _locals),
                        ):
                            return Endpoint(
                                url=interpolate(
                                    "https://networkmanager-fips.us-west-2.{PartitionResult#dnsSuffix}",
                                    p,
                                    _locals,
                                ),
                                properties={
                                    "authSchemes": [
                                        {
                                            "name": interpolate("sigv4", p, _locals),
                                            "signingName": interpolate(
                                                "networkmanager", p, _locals
                                            ),
                                            "signingRegion": interpolate(
                                                "us-west-2", p, _locals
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
                return Endpoint(
                    url=interpolate(
                        "https://networkmanager.us-west-2.{PartitionResult#dnsSuffix}",
                        p,
                        _locals,
                    ),
                    properties={
                        "authSchemes": [
                            {
                                "name": interpolate("sigv4", p, _locals),
                                "signingName": interpolate(
                                    "networkmanager", p, _locals
                                ),
                                "signingRegion": interpolate("us-west-2", p, _locals),
                            }
                        ]
                    },
                    headers={},
                )
    _locals: dict[str, Any] = {}
    raise EndpointError(
        interpolate("Invalid Configuration: Missing Region", p, _locals)
    )
    raise EndpointError("No endpoint rules matched")

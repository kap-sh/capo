"""Generated from Smithy shape ``com.amazonaws.route53domains#ExtraParamList``."""

from typing import TYPE_CHECKING, Any, TypeAlias

if TYPE_CHECKING:
    import capo_route_53_domains.types.extra_param

ExtraParamList: TypeAlias = list["capo_route_53_domains.types.extra_param.ExtraParam"]


# --- awsJson1_1 ser/de ---
def _serialize_aws_json_1_1(value: ExtraParamList) -> list:
    import capo_route_53_domains.types.extra_param

    out: list = []
    for item in value:
        out.append(
            capo_route_53_domains.types.extra_param._serialize_aws_json_1_1(item)
        )
    return out


def _deserialize_aws_json_1_1(data: list) -> ExtraParamList:
    import capo_route_53_domains.types.extra_param

    out: ExtraParamList = []
    for item in data:
        if item is None:
            continue
        out.append(
            capo_route_53_domains.types.extra_param._deserialize_aws_json_1_1(item)
        )
    return out


# --- rpcv2Cbor ser/de ---
def _serialize_cbor(value: ExtraParamList) -> list:
    import capo_route_53_domains.types.extra_param

    out: list = []
    for item in value:
        out.append(capo_route_53_domains.types.extra_param._serialize_cbor(item))
    return out


def _deserialize_cbor(data: list) -> ExtraParamList:
    import capo_route_53_domains.types.extra_param

    out: ExtraParamList = []
    for item in data:
        if item is None:
            continue
        out.append(capo_route_53_domains.types.extra_param._deserialize_cbor(item))
    return out


def _redact_sensitive(value: ExtraParamList) -> list[Any]:
    import capo_route_53_domains.types.extra_param

    return [
        capo_route_53_domains.types.extra_param._redact_sensitive(item)
        for item in value
    ]
